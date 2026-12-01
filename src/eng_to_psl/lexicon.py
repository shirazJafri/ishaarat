"""Map English words to PSL gloss IDs.

Lookup order for a content word: multi-word expression -> exact form -> lemma ->
out-of-vocabulary fallback. There is deliberately no automatic synonym search:
WordNet-style substitution was shown to change meaning in rule-based ISL systems
(e.g. sword -> steel; Ghosh & Mamidi, ICON 2022).
"""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass
from functools import cache
from importlib import resources
from typing import Literal

import yaml

Method = Literal["mwe", "exact", "lemma", "oov", "fingerspell", "number"]
OovPolicy = Literal["lemma", "fingerspell"]
# Token sources that count as "covered" by the sign lexicon.
RESOLVED_BY_LEXICON = frozenset({"exact", "lemma", "mwe", "number"})

_LETTER = re.compile(r"[A-Za-z]")
_ID_CHARS = re.compile(r"[^A-Z0-9'\-]+")


@dataclass(frozen=True)
class LexHit:
    gloss: str
    method: Method


@dataclass(frozen=True)
class Lexicon:
    forms: dict[str, str]
    core: frozenset[str]
    name: str
    sha256: str
    max_phrase_len: int

    def lookup(self, text: str, lemma: str) -> LexHit | None:
        t, lem = text.lower(), lemma.lower()
        if t in self.forms:
            return LexHit(self.forms[t], "exact")
        if lem in self.forms:
            return LexHit(self.forms[lem], "lemma")
        return None

    def resolve(self, text: str, lemma: str, pos: str, oov: OovPolicy) -> LexHit:
        """Resolve one word: lexicon, then digits, then fingerspelling for proper nouns
        (or everything under ``oov='fingerspell'``), then the uppercase lemma."""
        hit = self.lookup(text, lemma)
        if hit is not None:
            return hit
        if text.replace(",", "").isdigit():
            return LexHit(text.replace(",", ""), "number")
        if pos == "PROPN" or oov == "fingerspell":
            return LexHit(self.fingerspell(text), "fingerspell")
        return LexHit(self.oov_gloss(lemma), "oov")

    def lookup_phrase(self, texts: list[str], lemmas: list[str]) -> str | None:
        for words in (texts, lemmas):
            key = " ".join(w.lower() for w in words)
            if key in self.forms:
                return self.forms[key]
        return None

    @staticmethod
    def fingerspell(word: str) -> str:
        letters = [c.upper() for c in word if _LETTER.match(c)]
        return "*".join(letters) if letters else word

    @staticmethod
    def oov_gloss(lemma: str) -> str:
        gloss = _ID_CHARS.sub("-", lemma.upper().replace(" ", "-")).strip("-")
        return gloss or lemma


def _load(text_core: str, text_pk: str) -> Lexicon:
    core = yaml.safe_load(text_core)
    pk = json.loads(text_pk)
    forms: dict[str, str] = {}
    for entry in pk["entries"]:
        for form in entry["forms"]:
            forms.setdefault(form, entry["id"])
    digest = hashlib.sha256((text_core + text_pk).encode("utf-8")).hexdigest()
    return Lexicon(
        forms=forms,
        core=frozenset(s["id"] for s in core["signs"]),
        name=f"core-{core['version']}+{pk['name']}",
        sha256=digest,
        max_phrase_len=max(len(f.split()) for f in forms),
    )


@cache
def default_lexicon() -> Lexicon:
    base = resources.files("eng_to_psl.data").joinpath("lexicon")
    return _load(
        base.joinpath("core.yaml").read_text("utf-8"),
        base.joinpath("pk_hfad_1.json").read_text("utf-8"),
    )
