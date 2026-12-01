from eng_to_psl.grammar import default_grammar
from eng_to_psl.lexicon import default_lexicon


def test_every_rule_cites_a_source():
    g = default_grammar()
    assert all(r.source for r in g.clause_order)
    for section in (g.completive, g.existential, g.tense.past, g.tense.future):
        assert section.source


def test_grammar_signs_exist_in_lexicon():
    """Every sign a rule can emit must be a known gloss ID (core or pk-hfad-1)."""
    g, lex = default_grammar(), default_lexicon()
    known = set(lex.core) | set(lex.forms.values())
    emitted = {
        g.tense.past.sign,
        g.tense.future.sign,
        g.tense.duration_ago.sign,
        g.tense.duration_in.sign,
        g.completive.sign,
        g.existential.sign,
        g.negation.sign,
        g.negation.imperative_sign,
        g.negation.never_sign,
        g.negation.existential_sign,
        g.demonstratives.sign,
        *g.modals.signs.values(),
        *g.wh.signs.values(),
        *g.pronouns.signs.values(),
    }
    assert emitted - {None} <= known


def test_particle_order_covers_all_particles():
    assert sorted(default_grammar().particle_order.order) == [
        "completive",
        "modal",
        "negation",
        "question",
    ]


def test_clause_order_assumptions_used_by_linearizer():
    # Linearizer treats the first slot as the time frame and needs a predicate slot.
    slots = [r.slot for r in default_grammar().clause_order]
    assert slots[0] == "time"
    assert "predicate" in slots
    assert len(slots) == len(set(slots))
