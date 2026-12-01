"""Characterisation net: the full trace (gloss, fired rules, per-token provenance,
coverage) for every challenge item plus ``golden_sentences.txt``.

It records current behaviour, not correctness: it exists so refactors cannot change
output unnoticed. Regenerate deliberately with ``pytest --snapshot-update``.
"""

from pathlib import Path

import yaml

HERE = Path(__file__).parent
CHALLENGE = HERE.parent / "eval" / "challenge_set.yaml"
GOLDEN = HERE / "golden_sentences.txt"
FINGERSPELL = ["I swim.", "Ali eats a mango in Karachi.", "Hello, my name is Ali."]


def _sentences() -> list[str]:
    items = yaml.safe_load(CHALLENGE.read_text())["items"]
    golden = [ln.strip() for ln in GOLDEN.read_text().splitlines() if ln.strip()]
    return list(dict.fromkeys([it["en"] for it in items] + golden))


def test_golden_traces(translator, snapshot):
    traces = {s: [t.trace() for t in translator.gloss(s).sentences] for s in _sentences()}
    assert traces == snapshot


def test_golden_traces_fingerspell(translator, snapshot):
    traces = {
        s: [t.trace() for t in translator.gloss(s, oov="fingerspell").sentences]
        for s in FINGERSPELL
    }
    assert traces == snapshot
