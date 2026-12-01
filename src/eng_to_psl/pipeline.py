"""End-to-end: English text -> PSL gloss."""

from __future__ import annotations

import unicodedata
from dataclasses import dataclass, field
from functools import cache
from importlib.metadata import version as pkg_version
from typing import Any

import spacy
from spacy.language import Language

from .grammar import Grammar, default_grammar
from .lexicon import Lexicon, OovPolicy, default_lexicon
from .linearize import RESOLVED_BY_LEXICON, ClauseGloss, Linearizer
from .parse import Analyzer

SPACY_MODEL = "en_core_web_sm"
SENTENCE_SEPARATOR = " // "


@dataclass
class SentenceResult:
    english: str
    gloss: str
    clauses: list[ClauseGloss] = field(default_factory=list)

    def trace(self) -> dict[str, Any]:
        tokens = [t for c in self.clauses for t in c.tokens]
        words = [t for t in tokens if t.english is not None and t.source != "compound"]
        covered = [t for t in words if t.source in RESOLVED_BY_LEXICON | {"phrasal"}]
        return {
            "english": self.english,
            "gloss": self.gloss,
            "rules": list(dict.fromkeys(r for c in self.clauses for r in c.rules)),
            "tokens": [
                {"gloss": t.gloss, "source": t.source, "english": t.english} for t in tokens
            ],
            "lexicon_coverage": round(len(covered) / len(words), 3) if words else None,
        }


@dataclass
class GlossResult:
    gloss: str
    sentences: list[SentenceResult]


@cache
def load_nlp(model: str = SPACY_MODEL) -> Language:
    return spacy.load(model)


class Translator:
    def __init__(
        self,
        grammar: Grammar | None = None,
        lexicon: Lexicon | None = None,
        nlp: Language | None = None,
    ) -> None:
        self.grammar = grammar or default_grammar()
        self.lexicon = lexicon or default_lexicon()
        self.nlp = nlp or load_nlp()
        self.analyzer = Analyzer(self.grammar)
        self.linearizer = Linearizer(self.grammar, self.lexicon)

    def gloss(self, text: str, *, oov: OovPolicy = "lemma") -> GlossResult:
        text = " ".join(unicodedata.normalize("NFKC", text).split())
        doc = self.nlp(text)
        sentences: list[SentenceResult] = []
        for sent in doc.sents:
            if not any(t.is_alpha or t.like_num for t in sent):
                continue
            frame_tense: str | None = None
            clauses: list[ClauseGloss] = []
            for clause in self.analyzer.sentence(sent):
                clauses.append(self.linearizer.clause(clause, oov=oov, frame_tense=frame_tense))
                if clause.role in ("main", "adverbial", "relative"):
                    frame_tense = clause.tense
            gloss = " ".join(r for r in (c.render() for c in clauses) if r)
            sentences.append(SentenceResult(sent.text, gloss, clauses))
        return GlossResult(SENTENCE_SEPARATOR.join(s.gloss for s in sentences), sentences)

    def version_info(self) -> dict[str, str]:
        return {
            "service": pkg_version("eng-to-psl"),
            "grammar": f"{self.grammar.version}+{self.grammar.sha256[:12]}",
            "lexicon": f"{self.lexicon.name}+{self.lexicon.sha256[:12]}",
            "spacy": spacy.__version__,
            "parser_model": f"{self.nlp.meta['name']}-{self.nlp.meta['version']}",
        }
