from eng_to_psl.linearize import GlossToken, NmmSpan, render


def toks(*glosses):
    return [GlossToken(g, "test") for g in glosses]


def test_nested_question_and_negation_spans():
    t = toks("IX-2", "SIGN", "LIKE", "NOT")
    spans = [NmmSpan("q", 0, 4), NmmSpan("neg", 2, 4)]
    assert render(t, spans) == "[q IX-2 SIGN [neg LIKE NOT]]"


def test_empty_spans_are_ignored():
    assert render(toks("A", "B"), [NmmSpan("neg", 1, 1)]) == "A B"
