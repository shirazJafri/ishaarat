# Evaluation

## What exists now

- `eval/challenge_set.yaml`: 64 English sentences grouped into 17 linguistic phenomena. The expected glosses were **written from the literature and are not signer-validated** (`status: unvalidated`).
- `eval/run_eval.py`: reports these scores:
  - exact match for each phenomenon, which is the main automatic signal
  - corpus BLEU via sacreBLEU with `tokenize='none'`, with its signature printed
  - chrF
  - gloss WER (word error rate)
- `eval/baseline_rules_v0.1.0.json`: frozen results for this release, with every version identifier and output recorded.
- `eval/legacy_2022_outputs.json`: what the 2022 rules produce on the same set. The T5 grammar fixer was disabled because its model files were never committed, and the run used the modern spaCy model.
- `tests/test_invariance.py`: minimal-pair tests that need no gold glosses. For example, adding "not" must add `NOT`, and swapping a name must change only the fingerspelled word.

**How to read the scores.** The rules and the expected glosses were written by the same
person from the same sources, so a high exact-match score shows the code follows the
documented grammar. It does **not** show the output is good PSL. No automatic metric has
been validated for gloss output (Müller et al. 2023). Switching BLEU's tokenizer setting
alone can move it by about 15 points, so always report the signature.

## Making it a real benchmark

1. **Write a short gloss guide.** Start from `docs/gloss_conventions.md` and agree the notation with the signers before any annotation.
2. **Recruit at least two Deaf PSL signers,** plus an interpreter if possible, through FESF/Deaf Reach or a Deaf school such as the Hamza Foundation Academy. Pay and credit them. With their consent, record each signer's region and whether they are Deaf or hearing.
3. **Have them gloss independently.** Each signer glosses or corrects the challenge items without seeing the others' work. An overlap of 20–30% of items is enough to measure inter-annotator agreement. Keep **every acceptable variant** as an extra reference, and adjudicate disagreements.
4. **Settle the open questions.** The signers should decide:
   - the order of clause-final particles (`COMPLETE`, `NOT`, `G-WH`)
   - whether `LATER` and `BEFORE` should appear when no time adverbial is present
   - the sign IDs for lexicon gaps
5. **Freeze a held-out split.** Version-tag it and never use it to tune rules.
6. **Make human judgement the headline result.** Signers rate each output on a 0–6 scale for whether it would be understood correctly, judging against the English source, as in the WMT-SLT23 human evaluation. Report automatic metrics alongside, with bootstrap confidence intervals.

Do **not** use BERTScore or an LLM as the judge. These tools read gloss labels as English
words, so they treat `HOUSE` and `HOME` as near-identical even when those are different PSL
signs.

## Comparing against the 2022 system

`uv run python eval/run_eval.py --legacy eval/legacy_2022_outputs.json` shows both systems side by side.
The comparison is biased against the 2022 system for two reasons. It used English pronoun
words (`I` rather than `IX-1`) and wrote no non-manual spans, so it loses on notation as well
as grammar. Compare specific phenomena qualitatively:

| English | 2022 | now | Literature |
|---|---|---|---|
| I was not eating food. | `WAS I FOOD EAT NOW NOT` | `BEFORE IX-1 FOOD [neg EAT NOT]` | time first; no progressive marker (Z2000 §4.1.2) |
| Is the book interesting? | `BOOK INTERESTING YES-NO ?` | `[q BOOK INTERESTING]` | yes/no questions have no hand sign (Z2004q §4.2) |
| I will go to Lahore. | `I GO LAHORE AFTER` | `LATER IX-1 LAHORE GO` | future sign comes first (Z2000 §4.1.2) |
| She has a red car. | `SHE CAR RED HAVE` | `IX-3 RED CAR HAVE` | modifier before the noun (Z2000 §4.1.4) |
| I have eaten. | `I EAT FULL` | `IX-1 EAT COMPLETE` | completive is clause-final (Z2000 §3.3.1) |
