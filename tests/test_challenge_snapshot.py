"""Golden-output test: any change to the gloss of any challenge item shows up as a
reviewable snapshot diff. Regenerate deliberately with `pytest --snapshot-update`."""

from pathlib import Path

import yaml

SET = Path(__file__).parents[1] / "eval" / "challenge_set.yaml"


def test_challenge_set_outputs(translator, snapshot):
    items = yaml.safe_load(SET.read_text())["items"]
    assert {it["id"]: translator.gloss(it["en"]).gloss for it in items} == snapshot


def test_versions_are_pinned(translator, snapshot):
    info = translator.version_info()
    info.pop("service")
    assert info == snapshot
