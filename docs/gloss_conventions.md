# PSL gloss conventions (v0.1)

The output follows the typological conventions in Zeshan (2004, *Language* 80(1), fn. 1)
and Zeshan (2000, §1.3), adapted to a single line of plain text.

## Signs

| Notation | Meaning | Example |
|---|---|---|
| `WORD` | one sign, labelled with an uppercase English word | `BOOK` |
| `WORD-WORD` | one sign whose English label needs several words | `OLD-MAN`, `LAST-YEAR` |
| `A+B` | a compound of two signs | `TIME+G-WH` ('when'), `TWO+YEAR` |
| `A*L*I` | fingerspelling with the two-handed manual alphabet | names, words with no known sign under `oov=fingerspell` |
| `IX-1`, `IX-2`, `IX-3` | pointing (index) to the signer, the addressee, or a third-person location | pronouns I / you / he-she-it |
| `IX-1-PL`, `IX-PL` | plural pointing arc | we, they |
| `IX` | pointing to a location (this, that), placed after the noun | `BOOK IX` |
| `//` | sentence boundary | |

Every label is a lexicon ID, either from `data/lexicon/core.yaml` or `pk_hfad_1.json`, except for:
- words with no known sign under `oov=lemma`, which are glossed as their uppercase English lemma. The `debug` trace marks these as `oov`.
- bare digit numerals with no lexicon entry.

## Grammatical signs

| Gloss | Function | Position | Source |
|---|---|---|---|
| `BEFORE` | past time frame (Urdu *pehle*) | first | Z2000 §4.1.2 |
| `LATER` | future time frame | first | Z2000 §4.1.2 |
| `COMPLETE` | completive aspect (Urdu *ho gaya*); marks completion, **not** tense | clause-final | Z2000 §3.3.1 |
| `NOT` | neutral negation (*nahin*) | clause-final | Z2004neg §3.2 |
| `DON'T` | negative imperative (*nahin karo*) | clause-final | Z2000 §4.1.3 |
| `EXIST` | existential 'there is' (*hai*) | clause-final | Z2000 p.96 |
| `MUST` | 'have to / should' (*karo*) | clause-final | Z2000 p.95 |
| `G-WH` | the general question sign (*kya*) | clause-final | Z2004q §5 |

When more than one clause-final particle is present, they appear in the order
`COMPLETE`, then modal, then `NOT`/`DON'T`, then `G-WH`. **This order is not documented in the
literature. It is an assumption that needs to be checked with signers.**

## Non-manual markers (inline spans)

Non-manual markers are facial and head signals. They are written as bracketed spans over
the signs they accompany, and spans can nest:

| Span | Non-manual signal | Scope |
|---|---|---|
| `[neg …]` | headshake | from the predicate to the negation particle |
| `[q …]` | yes/no question: head forward, eyes wide, eye contact (no eyebrow raise) | the whole clause |
| `[whq …]` | wh-question facial expression | from the predicate to the end |
| `[cond …]` | condition: raised brows, then a nod and a pause | the conditional clause |

`[q IX-2 SIGN [neg LIKE NOT]]` means 'Don't you like sign language?' (Zeshan 2004q, ex. 3).

## What the gloss does not represent

- **Spatial grammar:** where referents are placed in signing space, verbs that move between those locations (e.g. `1-TEACH-2`), and the agreement auxiliary.
- **Classifiers and aspectual modulation:** repeated (iterative) and distributed (distributive) verb forms.
- **Mouthing:** Urdu or English mouth patterns that accompany signs.
- **Facial and head signals beyond the four spans above:** for example affirmative nods, topic marking, and adverbial facial expressions.
- **Regional variation in vocabulary.** The target variety is urban PSL as documented for Karachi.
- **Discourse context.** Each sentence opens its own time frame, whereas in signing the time frame carries over from one sentence to the next (Z2000 p.91).
