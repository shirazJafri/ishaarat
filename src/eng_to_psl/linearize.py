"""Clause frame -> ordered PSL gloss tokens with non-manual spans.

Ordering, particles and markers come from ``grammar.yaml``; this module only applies them.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from .frame import Clause, Compound, Constituent, NounPhrase, Piece, Sign, Tense, Word
from .grammar import Grammar
from .lexicon import Lexicon, OovPolicy

NMM_PRIORITY = {"cond": 0, "q": 1, "whq": 2, "neg": 3}
# Clause roles that open (and therefore set) the sentence's time frame.
FRAME_ROLES = ("main", "adverbial", "relative")


@dataclass(frozen=True)
class GlossToken:
    gloss: str
    source: str  # rule id, or lexicon method ("exact", "lemma", "mwe", "oov", ...)
    english: str | None = None


@dataclass(frozen=True)
class NmmSpan:
    label: str
    start: int
    end: int  # exclusive


@dataclass
class ClauseGloss:
    tokens: list[GlossToken] = field(default_factory=list)
    spans: list[NmmSpan] = field(default_factory=list)
    rules: list[str] = field(default_factory=list)

    def render(self) -> str:
        return render(self.tokens, self.spans)


def render(tokens: list[GlossToken], spans: list[NmmSpan]) -> str:
    spans = [s for s in spans if s.end > s.start]
    parts: list[str] = []
    for i, tok in enumerate(tokens):
        opening = sorted(
            (s for s in spans if s.start == i), key=lambda s: (-s.end, NMM_PRIORITY[s.label])
        )
        closing = sum(1 for s in spans if s.end == i + 1)
        prefix = "".join(f"[{s.label} " for s in opening)
        parts.append(prefix + tok.gloss + "]" * closing)
    return " ".join(parts)


class Linearizer:
    def __init__(self, grammar: Grammar, lexicon: Lexicon) -> None:
        self.g = grammar
        self.lex = lexicon
        self.slot_rules = {s.slot: s.rule for s in grammar.clause_order}
        self.first_person = grammar.pronouns.signs["i"]

    # ------------------------------------------------------------------ clauses
    def sentence(self, clauses: list[Clause], *, oov: OovPolicy) -> list[ClauseGloss]:
        """Linearise a sentence's clauses in order. PSL fixes the time frame once and
        keeps it (Z2000 p.91), so a clause repeating the open frame gets no marker."""
        frame_tense: Tense | None = None
        out: list[ClauseGloss] = []
        for clause in clauses:
            out.append(self._clause(clause, oov=oov, frame_tense=frame_tense))
            if clause.role in FRAME_ROLES:
                frame_tense = clause.tense
        return out

    def _clause(self, c: Clause, *, oov: OovPolicy, frame_tense: Tense | None) -> ClauseGloss:
        out = ClauseGloss(rules=list(c.notes))
        slots: list[tuple[str, list[Piece]]] = []

        time = self._constituents(c.time)
        if not time and c.role in FRAME_ROLES:
            marker = self._tense_marker(c)
            if marker is not None and c.tense != frame_tense:
                time = [marker]
        slots.append(("time", time))

        for rule in self.g.clause_order[1:]:
            if rule.slot == "complement":
                pieces = [p for sub in c.complement for p in self._embedded(sub)]
            else:
                pieces = self._constituents(getattr(c, rule.slot))
            if rule.slot == "subject" and self.g.pronouns.drop_first_person_subject:
                pieces = [
                    p for p in pieces if not (isinstance(p, Sign) and p.gloss == self.first_person)
                ]
            slots.append((rule.slot, pieces))

        for particle in self.g.particle_order.order:
            slots.append((particle, self._particle(c, particle)))

        if c.kind == "imperative" and self.g.imperative.particle and not c.negated:
            slots.append(("imperative", [Sign(self.g.imperative.particle, self.g.imperative.rule)]))

        ranges: dict[str, tuple[int, int]] = {}
        for name, pieces in slots:
            start = len(out.tokens)
            out.tokens.extend(self._resolve(pieces, oov))
            ranges[name] = (start, len(out.tokens))
            if pieces and name in self.slot_rules:
                out.rules.append(self.slot_rules[name])

        if c.kind == "polar" and self.g.polar_question.final_index:
            out.tokens.append(GlossToken("IX", self.g.polar_question.rule))

        self._spans(c, out, ranges)
        out.rules.extend(t.source for t in out.tokens if t.source.startswith("R-"))
        out.rules = list(dict.fromkeys(out.rules))
        return out

    def _embedded(self, c: Clause) -> list[Piece]:
        """Complement clause flattened into the matrix clause (no frame, no particles)."""
        pieces: list[Piece] = []
        for slot in ("subject", "indirect_object", "object", "oblique", "manner", "predicate"):
            pieces.extend(self._constituents(getattr(c, slot)))
        if c.negated:
            pieces.append(Sign(self.g.negation.sign, self.g.negation.rule))
        return pieces

    def _tense_marker(self, c: Clause) -> Sign | None:
        if c.tense == "past":
            t = self.g.tense.past
        elif c.tense == "future":
            t = self.g.tense.future
        else:
            return None  # present is unmarked
        return Sign(t.sign, t.rule)

    def _particle(self, c: Clause, kind: str) -> list[Piece]:
        g = self.g
        if kind == "completive" and c.perfect:
            return [Sign(g.completive.sign, g.completive.rule)]
        if kind == "modal" and c.modal is not None:
            return [Sign(g.modals.signs[c.modal], g.modals.rule)]
        if kind == "negation" and c.negated:
            neg = g.negation
            sign, rule = {
                "imperative": (neg.imperative_sign, neg.imperative_rule),
                "never": (neg.never_sign, neg.rule),
                "existential": (neg.existential_sign, neg.existential_rule),
            }.get(c.neg_kind, (neg.sign, neg.rule))
            return [Sign(sign, rule)]
        if kind == "question" and c.kind == "wh" and c.wh is not None:
            return [Sign(g.wh.signs.get(c.wh, g.wh.general), g.wh.rule)]
        return []

    def _spans(self, c: Clause, out: ClauseGloss, ranges: dict[str, tuple[int, int]]) -> None:
        n = len(out.tokens)
        pred_start, pred_end = ranges["predicate"]
        if c.negated:
            neg_start, neg_end = ranges["negation"]
            start = pred_start if pred_end > pred_start else neg_start
            out.spans.append(NmmSpan(self.g.negation.nmm, start, neg_end))
        if c.kind == "wh":
            start = pred_start if pred_end > pred_start else self._last_filled(ranges, n)
            out.spans.append(NmmSpan(self.g.wh.nmm, start, n))
            out.rules.append(self.g.wh.rule)
        if c.kind == "polar":
            out.spans.append(NmmSpan(self.g.polar_question.nmm, 0, n))
            out.rules.append(self.g.polar_question.rule)
        if c.conditional:
            out.spans.append(NmmSpan(self.g.conditional.nmm, 0, n))
            out.rules.append(self.g.conditional.rule)

    @staticmethod
    def _last_filled(ranges: dict[str, tuple[int, int]], n: int) -> int:
        """Start of the last non-empty pre-particle slot (wh scope when there is no predicate)."""
        best = n
        for name in ("subject", "indirect_object", "object", "oblique", "complement", "manner"):
            s, e = ranges[name]
            if e > s:
                best = s
        q_start = ranges["question"][0]
        return best if best < n else q_start

    # ------------------------------------------------------------------ noun phrases
    def _constituents(self, items: list[Constituent]) -> list[Piece]:
        pieces: list[Piece] = []
        for item in items:
            if isinstance(item, NounPhrase):
                pieces.extend(self._np(item))
            else:
                pieces.append(item)
        return pieces

    def _np(self, np: NounPhrase) -> list[Piece]:
        parts: dict[str, list[Piece]] = {
            "possessor": self._np(np.possessor) if np.possessor else [],
            "nominal_modifier": [p for m in np.nominal_modifiers for p in self._np(m)],
            "adjective": list(np.adjectives),
            "head": list(np.head),
            "apposition": [p for a in np.apposition for p in self._np(a)],
            "numeral": list(np.numerals),
            "quantifier": list(np.quantifiers),
            "demonstrative": (
                [Sign(self.g.demonstratives.sign, self.g.demonstratives.rule)]
                if np.demonstrative
                else []
            ),
        }
        pieces = [p for part in self.g.np_order.order for p in parts[part]]
        for conj in np.conjuncts:
            pieces.extend(self._np(conj))
        return pieces

    # ------------------------------------------------------------------ lexicon
    def _resolve(self, pieces: list[Piece], oov: OovPolicy) -> list[GlossToken]:
        tokens: list[GlossToken] = []
        i = 0
        while i < len(pieces):
            piece = pieces[i]
            if isinstance(piece, Sign):
                tokens.append(GlossToken(piece.gloss, piece.rule))
                i += 1
            elif isinstance(piece, Compound):
                parts = [self._resolve([p], oov) for p in piece.parts]
                gloss = "+".join(t.gloss for part in parts for t in part)
                english = " ".join(p.text for p in piece.parts if isinstance(p, Word))
                tokens.append(GlossToken(gloss, "compound", english))
                i += 1
            else:
                consumed, toks = self._resolve_words(pieces, i, oov)
                tokens.extend(toks)
                i += consumed
        return tokens

    def _resolve_words(
        self, pieces: list[Piece], i: int, oov: OovPolicy
    ) -> tuple[int, list[GlossToken]]:
        # longest run of adjacent English words, for multi-word signs
        run: list[Word] = []
        for p in pieces[i:]:
            if not isinstance(p, Word) or (run and p.i != run[-1].i + 1):
                break
            run.append(p)
        for n in range(min(len(run), self.lex.max_phrase_len), 1, -1):
            words = run[:n]
            texts, lemmas = [w.text for w in words], [w.lemma for w in words]
            phrasal = self.g.phrasal_verbs.get(" ".join(lemmas))
            if phrasal:
                return n, [GlossToken(phrasal, "phrasal", " ".join(texts))]
            gloss = self.lex.lookup_phrase(texts, lemmas)
            if gloss:
                return n, [GlossToken(gloss, "mwe", " ".join(texts))]
        word = pieces[i]
        assert isinstance(word, Word)
        if word.optional:
            return 1, []
        hit = self.lex.resolve(word.text, word.lemma, word.pos, oov)
        return 1, [GlossToken(hit.gloss, hit.method, word.text)]
