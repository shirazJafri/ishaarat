"""Language-neutral clause frame produced by English analysis and consumed by the linearizer.

The 2022 system reordered English tokens directly, which turned English auxiliaries
into signs ('was', 'Yes-No'). The frame instead records *features* (tense, aspect,
polarity, clause type) so PSL can express them the way PSL does: time frame first,
function particles last, questions and negation on the face.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal

ClauseKind = Literal["declarative", "wh", "polar", "imperative"]
ClauseRole = Literal["main", "adverbial", "conj", "relative", "complement"]
Tense = Literal["past", "present", "future"]
NegKind = Literal["plain", "imperative", "never", "existential"]


@dataclass(frozen=True)
class Word:
    """An English content word that still needs lexicon lookup."""

    text: str
    lemma: str
    pos: str
    i: int
    optional: bool = False  # dropped unless consumed by a phrase match


@dataclass(frozen=True)
class Sign:
    """A gloss fixed by a grammar rule."""

    gloss: str
    rule: str


@dataclass(frozen=True)
class Compound:
    """Signs joined with '+' (e.g. TWO+YEAR)."""

    parts: tuple[Word | Sign, ...]


Piece = Word | Sign | Compound


@dataclass
class NounPhrase:
    head: list[Piece]
    possessor: NounPhrase | None = None
    nominal_modifiers: list[NounPhrase] = field(default_factory=list)
    adjectives: list[Piece] = field(default_factory=list)
    apposition: list[NounPhrase] = field(default_factory=list)
    numerals: list[Piece] = field(default_factory=list)
    quantifiers: list[Piece] = field(default_factory=list)
    demonstrative: bool = False
    conjuncts: list[NounPhrase] = field(default_factory=list)


Constituent = NounPhrase | Piece


@dataclass
class Clause:
    role: ClauseRole = "main"
    kind: ClauseKind = "declarative"
    tense: Tense = "present"
    perfect: bool = False
    progressive: bool = False
    passive: bool = False
    negated: bool = False
    neg_kind: NegKind = "plain"
    existential: bool = False
    conditional: bool = False
    modal: str | None = None
    wh: str | None = None
    time: list[Constituent] = field(default_factory=list)
    subject: list[Constituent] = field(default_factory=list)
    indirect_object: list[Constituent] = field(default_factory=list)
    object: list[Constituent] = field(default_factory=list)
    oblique: list[Constituent] = field(default_factory=list)
    complement: list[Clause] = field(default_factory=list)
    manner: list[Constituent] = field(default_factory=list)
    predicate: list[Constituent] = field(default_factory=list)
    before: list[Clause] = field(default_factory=list)
    after: list[Clause] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)

    @property
    def explicit_time(self) -> bool:
        return bool(self.time)
