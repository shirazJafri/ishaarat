"""Score the service on the challenge set.

    uv run python eval/run_eval.py [--legacy eval/legacy_2022_outputs.json] [--json out.json]

Reports per-phenomenon exact-match pass rates (the primary automatic signal) plus
corpus BLEU, chrF and gloss WER against all acceptable references. Following
Müller et al. (2023), BLEU is computed with sacreBLEU, tokenize='none' (gloss tokens
are whitespace-separated), and its signature is printed. These metrics are NOT
validated for sign language gloss; human judgement by Deaf signers is the real test.
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path

import yaml
from sacrebleu.metrics import BLEU, CHRF

from eng_to_psl.pipeline import Translator

HERE = Path(__file__).parent


def wer(hyp: str, ref: str) -> float:
    h, r = hyp.split(), ref.split()
    d = list(range(len(h) + 1))
    for i, rw in enumerate(r, 1):
        prev, d[0] = d[0], i
        for j, hw in enumerate(h, 1):
            cur = min(d[j] + 1, d[j - 1] + 1, prev + (rw != hw))
            prev, d[j] = d[j], cur
    return d[len(h)] / max(len(r), 1)


def score(items: list[dict], outputs: dict[str, str]) -> dict:
    by_phen: dict[str, list[bool]] = defaultdict(list)
    hyps, wers = [], []
    n_refs = max(len(it["expected"]) for it in items)
    refs: list[list[str]] = [[] for _ in range(n_refs)]
    for it in items:
        hyp = outputs[it["id"]]
        by_phen[it["phenomenon"]].append(hyp in it["expected"])
        hyps.append(hyp)
        wers.append(min(wer(hyp, r) for r in it["expected"]))
        for k in range(n_refs):  # pad with the first reference (sacreBLEU needs equal streams)
            refs[k].append(it["expected"][k] if k < len(it["expected"]) else it["expected"][0])
    bleu, chrf = BLEU(tokenize="none"), CHRF()
    passed = sum(sum(v) for v in by_phen.values())
    return {
        "exact_match": round(passed / len(items), 3),
        "per_phenomenon": {
            k: f"{sum(v)}/{len(v)}" for k, v in sorted(by_phen.items(), key=lambda kv: kv[0])
        },
        "bleu": round(bleu.corpus_score(hyps, refs).score, 2),
        "bleu_signature": str(bleu.get_signature()),
        "chrf": round(chrf.corpus_score(hyps, refs).score, 2),
        "wer": round(sum(wers) / len(wers), 3),
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--set", default=HERE / "challenge_set.yaml", type=Path)
    ap.add_argument("--legacy", type=Path, help="JSON {id: gloss} from the 2022 system")
    ap.add_argument("--json", type=Path, help="write full results here")
    ap.add_argument("--show-failures", action="store_true")
    args = ap.parse_args()

    data = yaml.safe_load(args.set.read_text())
    items = data["items"]
    t = Translator()
    outputs = {it["id"]: t.gloss(it["en"]).gloss for it in items}
    results = {"set": data["version"], "status": data["status"], "version": t.version_info()}
    results["current"] = score(items, outputs)
    if args.legacy:
        legacy = json.loads(args.legacy.read_text())["outputs"]
        results["legacy_2022"] = score(items, {k: legacy[k].upper() for k in outputs})

    print(f"challenge set {data['version']} ({data['status']}), {len(items)} items")
    for name in ("current", "legacy_2022"):
        if name in results:
            print(f"\n== {name}")
            for k, v in results[name].items():
                print(f"  {k}: {v}")
    if args.show_failures:
        print("\n== failures")
        for it in items:
            if outputs[it["id"]] not in it["expected"]:
                print(f"  {it['id']:9} {it['en']:38} got {outputs[it['id']]!r}")
                print(f"  {'':9} {'':38} exp {it['expected'][0]!r}")
    if args.json:
        results["outputs"] = outputs
        args.json.write_text(json.dumps(results, indent=2) + "\n")


if __name__ == "__main__":
    main()
