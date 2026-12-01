"""Load and validate the declarative PSL grammar (``data/grammar.yaml``)."""

from __future__ import annotations

import hashlib
from functools import cache
from importlib import resources
from typing import Literal

import yaml
from pydantic import BaseModel, ConfigDict, Field

Confidence = Literal["high", "medium", "low"]
Slot = Literal[
    "time",
    "subject",
    "indirect_object",
    "object",
    "oblique",
    "complement",
    "manner",
    "predicate",
]
Particle = Literal["completive", "modal", "negation", "question"]
NpPart = Literal[
    "possessor",
    "nominal_modifier",
    "adjective",
    "head",
    "apposition",
    "numeral",
    "quantifier",
    "demonstrative",
]


class _Strict(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)


class SlotRule(_Strict):
    slot: Slot
    rule: str
    source: str
    confidence: Confidence


class ParticleOrder(_Strict):
    rule: str
    source: str
    confidence: Confidence
    order: list[Particle]


class NpOrder(_Strict):
    rule: str
    source: str
    confidence: Confidence
    order: list[NpPart]


class Cited(_Strict):
    rule: str
    source: str
    confidence: Confidence


class SignRule(_Strict):
    sign: str
    rule: str
    source: str
    confidence: Confidence


class Unmarked(_Strict):
    """A category PSL leaves unmarked (e.g. present tense)."""

    sign: None = None


class TenseRules(_Strict):
    past: SignRule
    future: SignRule
    present: Unmarked
    duration_ago: SignRule
    duration_in: SignRule


class Negation(_Strict):
    sign: str
    rule: str
    source: str
    confidence: Confidence
    nmm: str
    imperative_sign: str
    imperative_rule: str
    never_sign: str
    never_confidence: Confidence
    existential_sign: str
    existential_rule: str
    existential_source: str


class Modals(Cited):
    signs: dict[str, str]


class Wh(Cited):
    nmm: str
    general: str
    signs: dict[str, str]


class Nmm(Cited):
    nmm: str


class PolarQuestion(Nmm):
    final_index: bool


class Imperative(Cited):
    particle: str | None


class Pronouns(Cited):
    signs: dict[str, str]
    drop_first_person_subject: bool


class Demonstratives(Cited):
    sign: str
    words: list[str]


class Grammar(_Strict):
    version: str
    variety: str
    clause_order: list[SlotRule]
    particle_order: ParticleOrder
    np_order: NpOrder
    plural_marking: Cited
    tense: TenseRules
    completive: SignRule
    progressive: Cited
    negation: Negation
    existential: SignRule
    modals: Modals
    wh: Wh
    polar_question: PolarQuestion
    conditional: Nmm
    imperative: Imperative
    pronouns: Pronouns
    demonstratives: Demonstratives
    quantifiers: list[str]
    dropped: Cited
    keep_prepositions: list[str]
    time_words: list[str]
    locative_adverbs: list[str]
    weather_verbs: list[str]
    phrasal_verbs: dict[str, str]
    sha256: str = Field(default="", exclude=True)


def load_grammar_text(text: str) -> Grammar:
    data = yaml.safe_load(text)
    data["sha256"] = hashlib.sha256(text.encode("utf-8")).hexdigest()
    return Grammar.model_validate(data)


@cache
def default_grammar() -> Grammar:
    text = resources.files("eng_to_psl.data").joinpath("grammar.yaml").read_text("utf-8")
    return load_grammar_text(text)
