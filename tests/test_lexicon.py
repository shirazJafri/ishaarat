from eng_to_psl.lexicon import Lexicon, default_lexicon


def test_fingerspelling_uses_zeshan_asterisk_convention():
    assert Lexicon.fingerspell("Ali") == "A*L*I"
    assert Lexicon.fingerspell("O'Neil") == "O*N*E*I*L"


def test_oov_gloss_is_uppercase_hyphenated_lemma():
    assert Lexicon.oov_gloss("ice cream") == "ICE-CREAM"
    assert Lexicon.oov_gloss("eat") == "EAT"


def test_lookup_prefers_exact_form_then_lemma():
    lex = default_lexicon()
    assert lex.lookup("textbook", "textbook").gloss == "BOOK"
    hit = lex.lookup("books", "book")
    assert (hit.gloss, hit.method) == ("BOOK", "lemma")
    assert lex.lookup("xyzzy", "xyzzy") is None


def test_sense_conflated_forms_are_excluded():
    # The source groups 'green'/'leaf' under the NO sign; they must not map to NO.
    lex = default_lexicon()
    assert lex.lookup("green", "green") is None
    assert lex.lookup("leaf", "leaf") is None


def test_multiword_signs():
    lex = default_lexicon()
    assert lex.lookup_phrase(["old", "man"], ["old", "man"]) == "OLD-MAN"


def test_resolve_digits_pass_through_as_numbers():
    hit = default_lexicon().resolve("1,234", "1,234", "NUM", "lemma")
    assert (hit.gloss, hit.method) == ("1234", "number")


def test_resolve_known_digits_use_the_lexicon():
    assert default_lexicon().resolve("3", "3", "NUM", "lemma").gloss == "THREE"


def test_resolve_proper_nouns_are_fingerspelled():
    hit = default_lexicon().resolve("Sara", "sara", "PROPN", "lemma")
    assert (hit.gloss, hit.method) == ("S*A*R*A", "fingerspell")


def test_resolve_oov_policy():
    lex = default_lexicon()
    assert lex.resolve("swims", "swim", "VERB", "lemma").gloss == "SWIM"
    assert lex.resolve("swims", "swim", "VERB", "fingerspell").gloss == "S*W*I*M*S"
