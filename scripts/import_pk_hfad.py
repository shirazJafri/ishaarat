"""Build ``src/eng_to_psl/data/lexicon/pk_hfad_1.json`` from the open PSL dictionary.

Source: sign-language-translator/sign-language-datasets,
``parallel_texts/pk-dictionary-mapping.json`` (signs taught at Hamza Foundation
Academy for the Deaf, Lahore), licensed CC BY 4.0.
The commit is pinned so the generated lexicon is reproducible.

Usage:  uv run python scripts/import_pk_hfad.py [path/to/pk-dictionary-mapping.json]
Without a path the pinned file is downloaded.
"""

from __future__ import annotations

import json
import re
import sys
import urllib.request
from pathlib import Path

COMMIT = "8bb3ac7641c9be94faf75765c8489e5ee758fbba"
URL = (
    "https://raw.githubusercontent.com/sign-language-translator/sign-language-datasets/"
    f"{COMMIT}/parallel_texts/pk-dictionary-mapping.json"
)
OUT = Path(__file__).resolve().parents[1] / "src/eng_to_psl/data/lexicon/pk_hfad_1.json"

# Plain English forms only: lowercase words, spaces, apostrophes, hyphens, digits.
# Forms with a parenthesised sense note ("like(admire)") are sense-specific and skipped,
# so an ambiguous English word never silently maps to the wrong sign.
PLAIN = re.compile(r"^[a-z0-9][a-z0-9 '\-]*$")

# Forms listed under a sign whose other meaning they do not share in English (the
# dataset groups words by handshape/meaning family). Mapping them automatically
# would produce wrong signs, e.g. "green tree" -> NO TREE.
EXCLUDE_FORMS: dict[str, set[str]] = {
    "pk-hfad-1_not": {"green", "greenish", "leaf"},
}


def gloss_id(form: str) -> str:
    return re.sub(r"[ ]+", "-", form.strip()).replace("'", "").upper()


def main() -> None:
    if len(sys.argv) > 1:
        raw = Path(sys.argv[1]).read_text(encoding="utf-8")
    else:
        with urllib.request.urlopen(URL) as resp:
            raw = resp.read().decode("utf-8")
    groups = json.loads(raw)
    signs = groups[0]["mapping"]  # group 1 holds Urdu-specific compound tokens

    entries: list[dict] = []
    letters: list[str] = []
    seen_forms: dict[str, str] = {}
    conflicts: list[dict] = []

    for sign in signs:
        label: str = sign["label"]
        en = [f.strip().lower() for f in sign["token"].get("en", [])]
        if "(double-handed-letter)" in label:
            letters.append(label.split("_", 1)[1][0].upper())
            continue
        if "components" in sign:  # compounds of other signs (e.g. month names)
            continue
        excluded = EXCLUDE_FORMS.get(label, set())
        forms = [f for f in en if PLAIN.match(f) and f not in excluded]
        if not forms:
            continue
        # Numerals are listed digit-first ("3", "three"); prefer the word as the ID
        # (THREE), matching the gloss convention used for numerals in the literature.
        words = [f for f in forms if not f[0].isdigit()]
        gid = gloss_id(words[0] if forms[0][0].isdigit() and words else forms[0])
        kept = []
        for form in forms:
            if form in seen_forms and seen_forms[form] != gid:
                conflicts.append({"form": form, "kept": seen_forms[form], "dropped": gid})
                continue
            seen_forms[form] = gid
            kept.append(form)
        if kept:
            entries.append({"id": gid, "forms": kept, "source_label": label})

    out = {
        "name": "pk-hfad-1",
        "description": "PSL signs taught at Hamza Foundation Academy for the Deaf, Lahore.",
        "license": "CC-BY-4.0",
        "attribution": "sign-language-translator/sign-language-datasets (Mudassar Iqbal et al.)",
        "source_url": URL,
        "fingerspelling_alphabet": sorted(set(letters)),
        "entries": sorted(entries, key=lambda e: e["id"]),
        "form_conflicts": conflicts,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(entries)} entries, {len(letters)} letters, {len(conflicts)} conflicts -> {OUT}")


if __name__ == "__main__":
    main()
