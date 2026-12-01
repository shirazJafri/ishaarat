"""English analysis: spaCy dependency parse -> clause frames (see ``frame.py``).

This module knows English. It decides *what* a sentence says (tense, polarity,
participants, question type); ``linearize.py`` decides how PSL orders it.
"""

from __future__ import annotations

from collections.abc import Iterable

from spacy.tokens import Span, Token

from .frame import Clause, ClauseRole, Compound, Constituent, NounPhrase, Piece, Sign, Word
from .grammar import Grammar

WH_TAGS = {"WP", "WP$", "WRB", "WDT"}
FUTURE_MODALS = {"will", "shall", "'ll", "wo"}
PHRASAL_PARTICLES = {"back", "up", "down", "out", "away", "off", "over", "on"}
TIME_MODIFIERS = {"last", "next", "this", "every"}
SKIP_DEPS = {"punct", "cc", "mark", "case", "aux", "auxpass", "det", "dep", "preconj"}


def _word(tok: Token, *, optional: bool = False) -> Word:
    pos = tok.pos_
    if pos == "PROPN" and tok.is_sent_start and not tok.ent_type_:
        # Sentence-initial capitals ("Deaf people ...") are often mis-tagged as names;
        # without a named-entity label, treat the word as a common word.
        pos = "ADJ" if tok.dep_ == "amod" else "NOUN"
        return Word(text=tok.lower_, lemma=tok.lower_, pos=pos, i=tok.i, optional=optional)
    lemma = tok.text if pos == "PROPN" else tok.lemma_
    return Word(text=tok.text, lemma=lemma.lower(), pos=pos, i=tok.i, optional=optional)


class Analyzer:
    def __init__(self, grammar: Grammar) -> None:
        self.g = grammar
        self.time_words = set(grammar.time_words)
        self.quantifiers = set(grammar.quantifiers)
        self.demonstratives = set(grammar.demonstratives.words)
        self.locatives = set(grammar.locative_adverbs)
        self.weather = set(grammar.weather_verbs)
        self.pronouns = grammar.pronouns.signs

    # ------------------------------------------------------------------ sentence
    def sentence(self, sent: Span) -> list[Clause]:
        question = sent.text.rstrip().endswith("?")
        main = self.clause(sent.root, role="main", question=question)
        return list(_flatten(main))

    # ------------------------------------------------------------------ clause
    def clause(
        self,
        head: Token,
        *,
        role: ClauseRole,
        question: bool = False,
        inherit: Clause | None = None,
        relative_head: Token | None = None,
    ) -> Clause:
        c = Clause(role=role)
        verb, extra_children = self._resolve_periphrasis(head, c)
        children = list(verb.children) + extra_children
        children.sort(key=lambda t: t.i)
        aux = [ch for ch in children if ch.dep_ in ("aux", "auxpass")]
        if head.i != verb.i:
            aux += [ch for ch in head.children if ch.dep_ in ("aux", "auxpass")]

        self._tense_aspect(c, verb, aux)
        if inherit is not None and not aux:
            c.tense, c.perfect, c.modal = inherit.tense, inherit.perfect, inherit.modal

        copula = verb.lemma_ == "be"
        c.existential = copula and any(ch.dep_ == "expl" for ch in children)
        has_subject = any(ch.dep_ in ("nsubj", "nsubjpass", "csubj", "expl") for ch in children)
        allow_wh = role == "main" and question
        particle: Token | None = None

        for ch in children:
            dep = ch.dep_
            if dep in SKIP_DEPS or dep == "expl":
                continue
            if relative_head is not None and ch.tag_ in WH_TAGS | {"WDT"} and dep != "advmod":
                # relative pronoun -> the noun it stands for
                np = NounPhrase(head=[_word(relative_head)])
                self._place_argument(c, dep, np, copula)
                continue
            if dep == "neg":
                c.negated = True
                if ch.lemma_.lower() == "never":
                    c.neg_kind = "never"
                continue
            if (
                allow_wh
                and ch.tag_ in WH_TAGS
                and ch.lemma_.lower() in self.g.wh.signs
                and dep in ("advmod", "nsubj", "nsubjpass", "dobj", "attr", "pobj", "dative")
            ):
                c.wh = ch.lemma_.lower()
                continue
            if dep in ("nsubj", "csubj", "nsubjpass", "dobj", "dative", "attr", "oprd"):
                if dep == "nsubj" and ch.lower_ == "it" and verb.lemma_ in self.weather:
                    c.notes.append("R-WEATHER-IT-DROPPED")
                    continue
                if dep == "attr" and c.existential:
                    np = self.noun_phrase(ch, c, allow_wh)
                    c.subject.append(np)
                    continue
                if dep == "attr" and copula:
                    c.predicate.append(self.noun_phrase(ch, c, allow_wh))
                    continue
                self._place_argument(c, dep, self.noun_phrase(ch, c, allow_wh), copula)
            elif dep == "agent":
                for pobj in (t for t in ch.children if t.dep_ == "pobj"):
                    c.subject.append(self.noun_phrase(pobj, c, allow_wh))
                c.notes.append("R-PASSIVE-TO-ACTIVE")
            elif dep == "acomp":
                c.predicate.extend(self._adjective(ch))
            elif dep == "prep":
                self._prepositional(c, ch, copula, allow_wh)
            elif dep in ("npadvmod", "advmod", "tmod"):
                if self._adverbial(c, ch, verb, allow_wh):
                    particle = ch
            elif dep == "prt":
                particle = ch
            elif dep in ("xcomp", "ccomp"):
                c.complement.append(self.clause(ch, role="complement"))
            elif dep == "advcl":
                sub = self.clause(ch, role="adverbial")
                marks = {t.lemma_.lower() for t in ch.children if t.dep_ == "mark"}
                if marks & {"if", "unless"}:
                    sub.conditional = True
                    sub.negated = sub.negated or "unless" in marks
                    c.before.append(sub)
                elif ch.i < verb.i:
                    c.before.append(sub)
                else:
                    c.after.append(sub)
            elif dep == "conj" and ch.pos_ in ("VERB", "AUX"):
                c.after.append(self.clause(ch, role="conj", inherit=c))
            elif dep in ("relcl", "acl"):
                continue
            elif dep == "intj" and ch.lower_ != "please":
                c.manner.append(_word(ch))

        # predicate
        if c.existential:
            if not c.negated:
                c.predicate.append(Sign(self.g.existential.sign or "EXIST", "R-EXISTENTIAL"))
            else:
                c.neg_kind = "existential"
        elif not copula:
            c.predicate.append(_word(verb))
            if particle is not None:
                c.predicate.append(_word(particle, optional=True))

        if c.wh is not None:
            c.kind = "wh"
        elif allow_wh:
            c.kind = "polar"
        elif (
            role == "main"
            and not has_subject
            and verb.tag_ == "VB"
            and c.modal is None
            and c.tense == "present"
        ):
            c.kind = "imperative"
            if c.negated and any(a.lemma_ == "do" for a in aux):
                c.neg_kind = "imperative"
        return c

    def _resolve_periphrasis(self, head: Token, c: Clause) -> tuple[Token, list[Token]]:
        """'going to V' (future) and 'have to V' (obligation) become features of V."""
        xcomp = next(
            (
                ch
                for ch in head.children
                if ch.dep_ == "xcomp" and any(a.lower_ == "to" for a in ch.children)
            ),
            None,
        )
        if xcomp is None:
            return head, []
        aux_be = any(ch.dep_ == "aux" and ch.lemma_ == "be" for ch in head.children)
        if head.lemma_ == "go" and head.tag_ == "VBG" and aux_be:
            c.tense = "future"
            c.notes.append("R-GOING-TO-FUTURE")
        elif head.lemma_ == "have" and head.tag_ in ("VB", "VBP", "VBZ", "VBD"):
            c.modal = "have_to"
            c.notes.append("R-HAVE-TO-MODAL")
            if head.tag_ == "VBD":
                c.tense = "past"
        else:
            return head, []
        moved = [
            ch for ch in head.children if ch.i != xcomp.i and ch.dep_ not in ("aux", "auxpass")
        ]
        return xcomp, moved

    def _tense_aspect(self, c: Clause, verb: Token, aux: list[Token]) -> None:
        for a in aux:
            lemma = a.lemma_.lower()
            if a.tag_ == "MD":
                if lemma in FUTURE_MODALS:
                    c.tense = "future"
                elif lemma in self.g.modals.signs:
                    c.modal = lemma
        if c.tense != "future" and (verb.tag_ == "VBD" or any(a.tag_ == "VBD" for a in aux)):
            c.tense = "past"
        if verb.tag_ == "VBN" and any(a.lemma_ == "have" and a.dep_ == "aux" for a in aux):
            c.perfect = True
        if verb.tag_ == "VBG" and any(a.lemma_ == "be" and a.dep_ == "aux" for a in aux):
            c.progressive = True
        if any(a.dep_ == "auxpass" for a in aux):
            c.passive = True

    def _place_argument(self, c: Clause, dep: str, np: NounPhrase, copula: bool) -> None:
        if dep in ("nsubj", "csubj"):
            c.subject.append(np)
        elif dep == "nsubjpass":
            c.object.append(np)
        elif dep == "dative":
            c.indirect_object.append(np)
        elif dep == "attr" and copula:
            c.predicate.append(np)
        else:
            c.object.append(np)

    def _prepositional(self, c: Clause, prep: Token, copula: bool, allow_wh: bool) -> None:
        pobjs = [t for t in prep.children if t.dep_ == "pobj"]
        for pobj in pobjs:
            if self._is_time(pobj):
                c.time.append(self._time_np(pobj))
                continue
            if allow_wh and pobj.tag_ in WH_TAGS and pobj.lemma_.lower() in self.g.wh.signs:
                c.wh = pobj.lemma_.lower()
                continue
            np = self.noun_phrase(pobj, c, allow_wh)
            if prep.lemma_.lower() in self.g.keep_prepositions:
                np.nominal_modifiers.insert(0, NounPhrase(head=[_word(prep)]))
            if copula and not c.predicate and not c.existential:
                c.predicate.append(np)  # "The book is on the table" -> BOOK TABLE
            else:
                c.oblique.append(np)

    def _adverbial(self, c: Clause, adv: Token, verb: Token, allow_wh: bool) -> bool:
        """Place an adverbial; return True if it is a phrasal-verb particle."""
        lemma = adv.lemma_.lower()
        if lemma == "ago":
            unit = next((t for t in adv.children if t.dep_ == "npadvmod"), None)
            if unit is not None:
                nums = [_word(t) for t in unit.children if t.dep_ == "nummod"]
                parts: tuple[Word | Sign, ...] = (*nums, _word(unit))
                c.time.append(Compound(parts))
            c.time.append(Sign(self.g.tense.duration_ago.sign or "BEFORE", "R-DURATION-BEFORE"))
            return False
        if self._is_time(adv):
            c.time.append(self._time_np(adv))
            return False
        if lemma in self.locatives:
            c.oblique.append(_word(adv))
            return False
        if lemma in PHRASAL_PARTICLES and adv.i > verb.i:
            return True
        if adv.tag_ in WH_TAGS:  # subordinating 'when/where' outside questions
            return False
        c.manner.extend(self._adjective(adv))
        return False

    def _is_time(self, tok: Token) -> bool:
        if tok.lemma_.lower() in self.time_words:
            return True
        return tok.ent_type_ in ("DATE", "TIME") and tok.pos_ in ("NOUN", "PROPN", "ADV")

    def _time_np(self, tok: Token) -> Constituent:
        mods = [t for t in tok.children if t.dep_ == "amod" and t.lower_ in TIME_MODIFIERS]
        if mods:  # LAST-YEAR, NEXT-WEEK: one sign (Z2004q fn.1 convention)
            text = f"{mods[0].lower_} {tok.lemma_.lower()}"
            return Word(text=text, lemma=text, pos="NOUN", i=tok.i)
        nums = [_word(t) for t in tok.children if t.dep_ == "nummod"]
        if nums:
            return Compound((*nums, _word(tok)))
        return _word(tok)

    def _adjective(self, tok: Token) -> list[Piece]:
        pieces: list[Piece] = [
            _word(t) for t in tok.children if t.dep_ == "advmod" and t.tag_ not in WH_TAGS
        ]
        pieces.append(_word(tok))
        return pieces

    # ------------------------------------------------------------------ noun phrase
    def noun_phrase(self, tok: Token, c: Clause, allow_wh: bool) -> NounPhrase:
        key = tok.lower_
        if tok.tag_ in ("PRP", "PRP$") and key in self.pronouns:
            return NounPhrase(head=[Sign(self.pronouns[key], "R-INDEX-PRONOUN")])
        np = NounPhrase(head=[_word(tok)])
        for ch in tok.children:
            dep, lemma = ch.dep_, ch.lemma_.lower()
            if dep == "poss":
                np.possessor = self.noun_phrase(ch, c, allow_wh)
                if allow_wh and ch.tag_ == "WP$":
                    c.wh, np.possessor = "whose", None
            elif dep == "compound":
                np.nominal_modifiers.append(self.noun_phrase(ch, c, allow_wh))
            elif dep == "amod":
                how = any(t.lower_ == "how" for t in ch.children)
                if how and allow_wh and lemma in ("many", "much"):
                    c.wh = f"how_{lemma}"
                elif lemma in self.quantifiers:
                    np.quantifiers.append(_word(ch))
                else:
                    np.adjectives.extend(self._adjective(ch))
            elif dep == "nummod":
                np.numerals.extend(_word(t) for t in ch.subtree if t.dep_ != "punct")
            elif dep in ("det", "predet"):
                if lemma in self.demonstratives:
                    np.demonstrative = True
                elif lemma in self.quantifiers:
                    np.quantifiers.append(_word(ch))
                elif lemma == "no":
                    c.negated = True
                elif allow_wh and ch.tag_ in WH_TAGS and lemma in self.g.wh.signs:
                    c.wh = lemma
            elif dep == "prep":
                for pobj in (t for t in ch.children if t.dep_ == "pobj"):
                    np.nominal_modifiers.append(self.noun_phrase(pobj, c, allow_wh))
            elif dep == "appos":
                np.apposition.append(self.noun_phrase(ch, c, allow_wh))
            elif dep == "conj":
                np.conjuncts.append(self.noun_phrase(ch, c, allow_wh))
            elif dep in ("relcl", "acl") and ch.pos_ in ("VERB", "AUX"):
                c.before.append(self.clause(ch, role="relative", relative_head=tok))
            elif dep == "advmod" and ch.tag_ not in WH_TAGS:
                np.adjectives.append(_word(ch))
        return np


def _flatten(c: Clause) -> Iterable[Clause]:
    for b in c.before:
        yield from _flatten(b)
    yield c
    for a in c.after:
        yield from _flatten(a)
