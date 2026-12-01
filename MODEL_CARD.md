# Model card: eng-to-psl rules v0.1.0

## What it is

A deterministic, rule-based system that maps English text to Pakistan Sign Language (PSL)
gloss. It uses no machine-learned components except the spaCy English parser
(`en_core_web_sm` 3.8.0, pinned).

## Intended use

- As an intermediate representation for research prototypes, such as sign-video or avatar renderers, or teaching material reviewed by signers.
- As a transparent baseline for future English→PSL work. Every rule is traceable to a source.

## Out of scope

- Replacing Deaf signers or interpreters, or presenting the output as "PSL translation" to end users.
- High-stakes settings: medical, legal, emergency, education assessment.

## Target variety

Urban PSL as documented for Karachi by Zeshan (2000). Zeshan treats it as the same
language as the North Indian varieties and calls it Indo-Pakistani Sign Language. Its
grammar has never been compared across Pakistani regions. Vocabulary comes from a
Lahore-based dictionary (Hamza Foundation Academy, via the CC BY 4.0 `pk-hfad-1` dataset).

## Evaluation

The only evaluation so far is a 64-item challenge set whose expected glosses were drafted
from the literature and **not validated by Deaf signers**. Exact match is 0.984. That
measures whether the code follows the written rules, not PSL quality. See
[docs/evaluation.md](docs/evaluation.md).

## Known limitations

- **Evidence base:** the grammar rests mostly on one researcher's 1990s Karachi data. Two key sources could not be accessed: Zeshan 2003 (possessives, number) and Zeshan 2006 (regional variation).
- **Particle order:** the relative order of the clause-final particles (`COMPLETE` / modal / `NOT` / `G-WH`) is an undocumented assumption.
- **Information loss:** spatial grammar, classifiers, verbs that move between locations, mouthing and most facial and head signals are not represented.
- **Lexicon coverage:** the lexicon has 562 signs. Other words become uppercase English lemmas, or are fingerspelled under `oov=fingerspell`. These are not verified signs.
- **Parser errors carry through.** For example, "Don't you like sign language?" is misparsed by the small spaCy model.
- **Sentence-by-sentence processing:** each sentence opens its own time frame, whereas PSL carries the frame across a conversation.
- **Lexicon conflation:** some dataset entries group several English words by meaning family, e.g. HAPPINESS ← happy. Known wrong groupings are excluded in `scripts/import_pk_hfad.py`.

## Ethics

Gloss is a lossy linguistic notation that Deaf people do not read or write. Treating it as
translation is a recognised bias in sign-language AI (Desai et al. 2024). Future versions
should be co-designed with Deaf PSL signers, and their contributions should be paid and
credited.
