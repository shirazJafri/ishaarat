"""Label-free behavioural tests (CheckList-style minimal pairs).

They need no gold PSL references: they check that one English change causes exactly
the corresponding PSL change.
"""

import pytest


def test_adding_not_adds_clause_final_neg_and_headshake(gloss):
    assert gloss("I like tea.") == "IX-1 TEA LIKE"
    assert gloss("I do not like tea.") == "IX-1 TEA [neg LIKE NOT]"


@pytest.mark.parametrize(
    ("text", "time_sign"),
    [("She went home yesterday.", "YESTERDAY"), ("She will go home tomorrow.", "TOMORROW")],
)
def test_time_word_only_changes_the_time_sign(gloss, text, time_sign):
    out = gloss(text)
    assert out.split()[0] == time_sign
    assert out.split()[1:] == ["IX-3", "HOUSE", "GO"]


def test_name_swap_only_changes_fingerspelling(gloss):
    a, b = gloss("My name is Ali."), gloss("My name is Sara.")
    assert a.split()[:-1] == b.split()[:-1]
    assert (a.split()[-1], b.split()[-1]) == ("A*L*I", "S*A*R*A")


def test_plural_is_not_marked(gloss):
    assert gloss("I like the book.") == gloss("I like the books.")


def test_progressive_adds_no_marker(gloss):
    assert gloss("I eat food.") == gloss("I am eating food.")


def test_question_word_is_clause_final(gloss):
    for text in ("Where do you live?", "Who ate the food?", "When will you come?"):
        assert gloss(text).endswith("G-WH]")


def test_polar_question_has_no_manual_yes_no_sign(gloss):
    out = gloss("Do you like tea?")
    assert out.startswith("[q ")
    assert "YES" not in out


def test_output_is_deterministic(translator):
    text = "If it rains, I will not go to school."
    assert len({translator.gloss(text).gloss for _ in range(3)}) == 1


def test_oov_fingerspell_policy(gloss):
    assert gloss("I swim.", oov="fingerspell") == "IX-1 S*W*I*M"
    assert gloss("I swim.") == "IX-1 SWIM"


def test_nested_clauses_keep_their_content(gloss):
    # Clauses inside a complement are emitted as their own clauses around the matrix.
    assert gloss("She said that the man who left is tall.") == "BEFORE MAN LEAVE IX-3 MAN TALL SAY"
    assert gloss("He thinks that it rained because I left.") == "IX-3 RAIN THINK BEFORE IX-1 LEAVE"
