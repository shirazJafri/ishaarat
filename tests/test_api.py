import pytest
from fastapi.testclient import TestClient

from eng_to_psl.api import MAX_CHARS, app


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as c:
        yield c


def test_gloss_returns_gloss_and_versions(client):
    r = client.post("/gloss", json={"text": "I was not eating food."})
    assert r.status_code == 200
    body = r.json()
    assert body["gloss"] == "BEFORE IX-1 FOOD [neg EAT NOT]"
    assert body["sentences"] == [body["gloss"]]
    assert set(body["version"]) == {"service", "grammar", "lexicon", "spacy", "parser_model"}
    assert "debug" not in body


def test_debug_includes_rules_and_coverage(client):
    body = client.post("/gloss?debug=true", json={"text": "Where do you live?"}).json()
    trace = body["debug"][0]
    assert "R-WH-FINAL" in trace["rules"]
    assert 0 <= trace["lexicon_coverage"] <= 1


def test_multiple_sentences(client):
    body = client.post("/gloss", json={"text": "I am hungry. I want food."}).json()
    assert body["gloss"] == "IX-1 HUNGRY // IX-1 FOOD WANT"


@pytest.mark.parametrize("text", ["", "x" * (MAX_CHARS + 1)])
def test_rejects_empty_or_oversized_input(client, text):
    assert client.post("/gloss", json={"text": text}).status_code == 422


def test_healthz(client):
    assert client.get("/healthz").json()["status"] == "ok"
