import pytest

from eng_to_psl.pipeline import Translator


@pytest.fixture(scope="session")
def translator() -> Translator:
    return Translator()


@pytest.fixture(scope="session")
def gloss(translator):
    def _gloss(text: str, **kw) -> str:
        return translator.gloss(text, **kw).gloss

    return _gloss
