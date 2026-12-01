# Evaluating and Engineering a Low-Resource English→PSL Text-to-Gloss Service

## Q1. Which metrics are used for gloss output, what are their weaknesses, and what do signed-language NLP researchers recommend instead?

### Takeaway
BLEU, chrF, ROUGE, METEOR, WER and BERTScore are all used on gloss output, but none has been validated for it. If BLEU is used, it should be computed with sacreBLEU with internal tokenization turned off and the signature reported. chrF is a reasonable companion metric. The field's shared tasks rank systems by human evaluation (source-based direct assessment by trained signers and interpreters) and treat automatic metrics as secondary. Glosses lose information in a way no metric can recover, so a high score does not mean the output is a correct signed utterance.

### Cited Findings
- Müller et al. (ACL 2023), reviewing gloss-translation papers: "BLEU was never validated empirically as an evaluation metric for gloss output." They also say "BLEU with standard settings and tools is inappropriate for gloss outputs." — [Müller et al. 2023, Considerations for meaningful SLT based on glosses](https://ar5iv.labs.arxiv.org/html/2211.15464) ([ACL Anthology](https://aclanthology.org/2023.acl-short.60))
- The same paper recommends: "Compute BLEU with SacreBLEU, report metric signatures and disable internal tokenization for gloss outputs." It finds that "All but four papers do not contain enough information about how exactly BLEU was computed." — [Müller et al. 2023](https://ar5iv.labs.arxiv.org/html/2211.15464)
- Tokenization inflates scores. "Computing BLEU with tokenization on glosses leads to seemingly better scores but is misleading." For example, a `$` gets split off as its own token, and "using or omitting tokenization leads to a difference of 15 BLEU." — [Müller et al. 2023](https://ar5iv.labs.arxiv.org/html/2211.15464)
- On chrF: "Other string-based metrics such as CHRF may be viable alternatives for gloss evaluation," and its correlation with human judgement "is at least as good as BLEU's." — [Müller et al. 2023](https://ar5iv.labs.arxiv.org/html/2211.15464)
- Glosses must be preprocessed in a corpus-specific way, for example by stripping citation-form markers and merging phonological variants that mean the same thing, because "Particular gloss parts are not relevant for translation." — [Müller et al. 2023](https://ar5iv.labs.arxiv.org/html/2211.15464)
- On the limits of glosses: "gloss translation suffers from an inherent and irrecoverable information loss", "a linear sequence of glosses is not an adequate representation of a signed utterance", and "Sign language users generally do not read or write glosses in their everyday lives." — [Müller et al. 2023](https://ar5iv.labs.arxiv.org/html/2211.15464)
- WMT-SLT23 findings: "no automatic metrics are validated empirically" for SLT. When the target is a sign language, "no automatic metric is known at the time of writing, and the only viable evaluation method is human evaluation." — [Müller et al. 2023, WMT-SLT23 Findings](https://aclanthology.org/2023.wmt-1.4)
- WMT-SLT23 based its official ranking on human evaluation only. Automatic metrics (BLEU and chrF via sacreBLEU 2.2.0, BLEURT-20) were reported as a complement, with 95% bootstrap confidence intervals over 1000 resamples. The published signatures were `BLEU|nrefs:1|bs:1000|seed:12345|case:mixed|eff:no|tok:13a|smooth:exp|version:2.2.0` and `chrF2|nrefs:1|bs:1000|seed:12345|case:mixed|eff:yes|nc:6|nw:0|space:no|version:2.2.0`. Note that this was sign→text, so the output was German text, not gloss, and `tok:13a` was appropriate there. — [WMT-SLT23 Findings](https://aclanthology.org/2023.wmt-1.4)
- WMT-SLT23 notes that learned metrics such as COMET correlate better with humans, but source-based learned metrics "cannot be used" when the source is not text. — [WMT-SLT23 Findings](https://aclanthology.org/2023.wmt-1.4)
- WMT-SLT23 human evaluation protocol:
  - Raters gave source-based direct assessment with document context plus Scalar Quality Metric, on a 0–100 slider marked at 0–6, in the Appraise platform.
  - There were three raters, all native German speakers and trained DSGS interpreters.
  - The reference translation and the baseline were mixed in as extra "systems".
  - Raw scores were not z-normalised, because so many items scored zero.
  - Agreement was measured with Fleiss κ after binning scores into 7 bins, which the authors call "an approximation". Inter-annotator κ was 0.80 ± 0.01, and intra-annotator agreement was measured on 134 items rated twice.
  — [WMT-SLT23 Findings](https://aclanthology.org/2023.wmt-1.4); scripts are in [WMT-SLT/wmt-slt23 GitHub](https://github.com/WMT-SLT/wmt-slt23)
- An LLM text-to-gloss study (ASL, 2024) reported BLEU 9.52, ROUGE 0.42, METEOR 0.16, chrF 23.99, WER 2.146 and BERTScore F1 0.80. It called BERTScore "the best indicator of translation success" because "the semantic representation of tokens is more important in glossing than the specific n-gram differences." Its "ground truth" was the output of its own rule-based heuristic, since "no human-annotated ASL ground truth exists", and it queried gpt-3.5-turbo at temperature=1. — [İnan et al. 2024, arXiv:2410.14026](https://arxiv.org/pdf/2410.14026)
- Bragg et al. (2019) call for error metrics "developed by the Deaf community, beyond the current standard of WER," and recommend Wizard-of-Oz studies to find out how accurate a system must be before users accept it. — [Bragg et al. 2019](https://ar5iv.labs.arxiv.org/html/1908.08597)
- Desai et al. (2024) found that "All papers report overall metrics on datasets exclusively," which hides trade-offs between signs and between user groups. — [Desai et al. 2024](https://arxiv.org/html/2403.02563v1)

### Inferences
- **Weaknesses of each metric for gloss:**
  - BLEU and ROUGE-L punish legitimate variation in word order. Sign languages allow flexible order, such as topic-comment, so this matters.
  - BLEU and ROUGE-L also give no credit for a near-synonymous gloss ID.
  - WER is harsh with a single reference.
  - chrF rewards surface character overlap between English-derived gloss labels, so a wrong sign whose label is spelled like the right one still scores well.
  - BERTScore and other embedding metrics treat glosses as English words. They will rate HOUSE and HOME as near-identical even if they are different PSL signs, and they ignore grammatical markers. The İnan et al. result also shows the danger of using a rule-based system's output as the reference: that measures agreement between the two systems, not quality.
- **Recommended automatic metric bundle for this project.** Report all of these on a pinned gold set, always with the sacreBLEU signature and bootstrap CIs, and never use them as the headline claim:
  - sacreBLEU BLEU with `tokenize='none'` and a fixed case setting.
  - chrF.
  - Exact sentence match.
  - Gloss-level WER.
  - Per-phenomenon pass rates from the challenge suite (see Q2).
- **Better primary metrics.** Use phenomenon-level pass/fail plus a small human rating by PSL signers. Raters should score each sentence on a 0–6 SQM-style scale for "would a signer understand this sequence correctly", rated with the English source visible (source-based).
- Any LLM-as-judge or embedding metric should only be used after checking its agreement against a few dozen human-rated items. No validated LLM-judge exists for gloss (see Gaps).

### Gaps
- I found no study that validates any automatic metric, including BERTScore, COMET or LLM-as-judge, against human judgements for text→gloss output specifically.
- I found no published PSL gloss benchmark or PSL metric study.
- A 2026 LREC pilot compares GPT-4-turbo, Grok 3, DeepSeek-V3 and Gemini 2.0 Flash for Kazakh-Russian SL conceptual glosses ([Kozhirbayev & Imashev 2026](https://www.sign-lang.uni-hamburg.de/lrec/pub/kozhirbayev-imashev-2026-llm.html)). I did not read its evaluation method.

## Q2. How can a small gold test set be built cheaply and reliably?

### Takeaway
Build a small, phenomenon-organised challenge set (roughly 100–300 sentences) rather than a large random corpus.
- Write a short gloss-convention guideline first.
- Have it annotated or validated by at least two Deaf PSL signers and/or PSL interpreters.
- Measure agreement on an overlapping subset, and allow several acceptable references per item.

This follows the challenge-set methodology of MT (Isabelle et al. 2017), behavioral testing (CheckList), and the WMT-SLT human-evaluation setup.

### Cited Findings
- **Challenge sets:** a small set of hand-built difficult examples "designed using expert linguistic knowledge to probe an MT system's capabilities", built around specific divergences between the two languages and judged manually. Their limits are that judging needs native speakers and does not scale. — [Isabelle, Cherry & Foster 2017](https://arxiv.org/abs/1704.07431v2)
- ACES (WMT 2022) organises its challenge-set phenomena using the MQM error ontology, from character-level errors to discourse. — [Amrhein et al. 2022, ACES](https://arxiv.org/pdf/2210.15615.pdf)
- **CheckList** defines three kinds of test:
  - Minimum Functionality Tests: simple labelled cases per capability, "inspired by software unit tests".
  - Invariance tests: label-preserving perturbations.
  - Directional Expectation tests.
  INV and DIR tests need no gold labels. In a user study, practitioners using CheckList created about 2× more tests and found about 3× more bugs. — [Ribeiro et al. 2020](https://aclanthology.org/2020.acl-main.442)
- **Raters:** WMT-SLT23 used trained interpreters with prior MT-evaluation experience, gave them custom guidelines (the full text is in the paper's appendix), and had them give feedback afterwards. The organisers note open questions about "what the ideal profile (e.g. hearing status, language proficiency) for evaluators should be." — [WMT-SLT23 Findings](https://aclanthology.org/2023.wmt-1.4)
- **Who should rate:** Desai et al. warn that "the majority of sign language interpreters are hearing users." They also warn that interpreter-only data and inconsistent definitions of "fluency" introduce bias, and that 12 of 43 datasets do not disclose who the data came from. — [Desai et al. 2024](https://arxiv.org/html/2403.02563v1)
- **Document the gloss system:** "Virtually no paper describes the underlying design of the gloss system they are predicting." — [Desai et al. 2024](https://arxiv.org/html/2403.02563v1)
- Yin et al. note that glosses lack a shared standard across corpora and are language-specific. — [Yin et al. 2021](https://ar5iv.labs.arxiv.org/html/2105.05222)
- Bragg et al. call to "Standardize the annotation system" and to record demographic and collection metadata. — [Bragg et al. 2019](https://ar5iv.labs.arxiv.org/html/1908.08597)
- **Agreement measurement:** WMT-SLT used Fleiss κ, binned, on a continuous scale, and measured intra-rater consistency by repeating 134 items. — [WMT-SLT23 Findings](https://aclanthology.org/2023.wmt-1.4)
- **PSL phenomena to cover:** Zeshan's IPSL descriptions cover morphology, directionality (directional verbs), aspectual modulation, numeral incorporation and syntax ([Zeshan 2000, Sign Language in Indo-Pakistan](https://cse.iitk.ac.in/users/amit/books/zeshan-2000-sign-language-in.html); [Zeshan 2003, IPSL grammar outline](https://muse.jhu.edu/article/37893)). They also cover negative and interrogative constructions, with regional variation ([Zeshan ed., Interrogative and Negative Constructions in Sign Languages](https://library.oapen.org/bitstream/handle/20.500.12657/33840/453832.pdf)). Across sign languages, negation uses head and face non-manuals, and independent negative particles are the dominant manual strategy ([Zeshan 2004, Hand, head and face](https://pure.mpg.de/pubman/item/item_58368_2/component/file_58369/Zeshan_2004_hand.pdf)).
- Earlier English→PSL work formalised its transfer rules as a context-free grammar used both to translate and to validate PSL output. — [Cognitive Computation 2020 (via Unpaywall)](https://unpaywall.org/10.1007%2FS12559-020-09731-7); [Sign4PSL, CMC 2022](https://www.techscience.com/cmc/v70n2/44635/html)

### Inferences
- **Cheap, reliable recipe for a solo developer:**
  1. Write a 2–4 page gloss convention doc covering label spelling, how to mark non-manuals (for example `NEG` or `q` tiers), fingerspelling (`fs-` or hyphenation), indexing/pointing (`IX`), time markers, and what is deliberately not represented.
  2. Draft about 15–30 English sentences for each phenomenon. Suggested buckets:
     - Basic SVO→PSL order
     - Negation (particle vs. non-manual)
     - Yes/no questions
     - Wh-questions (position of the wh-sign)
     - Tense and time adverbials (time-first)
     - Aspect
     - Plurals and numerals (numeral incorporation)
     - Pronouns and indexing
     - Directional verbs
     - Copula and article deletion
     - Possessives
     - Conditionals
     - Compound or multi-clause sentences
     - Fingerspelled names
     - Out-of-vocabulary words
     - Urdu/English named entities
  3. Ask two PSL signers, ideally Deaf, plus optionally one interpreter, to write or correct the gloss independently for an overlapping 20–30% subset. Compute agreement on that subset, either exact match per sentence or Krippendorff's α / Cohen's κ on per-phenomenon "acceptable/unacceptable" judgements. Then adjudicate and store every acceptable variant as an additional reference.
  4. Pay raters, and record rater metadata (Deaf/hearing, region such as Karachi or Lahore, age of acquisition) with consent.
- Use CheckList-style INV and DIR tests to expand coverage without gold labels. Examples:
  - Swapping a name should change only the fingerspelled token.
  - Adding "not" must add the negation marker.
  - Changing "yesterday" to "tomorrow" must change only the time sign.
- Freeze the test set with a version tag and a held-out split. Never tune grammar rules on the held-out items.

### Gaps
- I found no published inter-annotator agreement figures for gloss annotation of PSL or IPSL.
- I found no source specifying PSL non-manual or time-marker glossing conventions. Zeshan's book is the likely primary source, but I did not read its full text.
- I found no cost data for paying PSL raters.

## Q3. What are the ethical and community considerations?

### Takeaway
All three requested position papers converge. Deaf signers should be involved from the start, not only at evaluation time. Glosses are a partial linguistic annotation, not a translation and not a writing system Deaf people read. Systems should not claim to "solve" communication. Presenting gloss output as "English→PSL translation" overstates what the system does.

### Cited Findings
- **Yin et al. 2021** urge four things:
  - "the adoption of an efficient tokenization method"
  - linguistically-informed models
  - real-world signed language data
  - "the inclusion of local signed language communities as an active and leading voice."
  — [Yin et al. 2021 (ACL)](https://www.aclanthology.org/2021.acl-long.570)
- Yin et al. on glosses: "Linear gloss annotations are also an imprecise representation of signed language." They do not capture simultaneous cues such as body posture and eye gaze, and they "cannot fully capture the spatial constructions of signed languages." The authors also say researchers should work "alongside" and "under the direction of" Deaf communities. — [Yin et al. 2021](https://ar5iv.labs.arxiv.org/html/2105.05222)
- **Bragg et al. 2019** (ASSETS best paper) list five calls to action:
  1. Involve Deaf team members throughout.
  2. Focus on real-world applications.
  3. Develop UI guidelines.
  4. Build larger, more representative public datasets.
  5. Standardise annotation.
  They warn that all-hearing teams are ill-equipped, and that systems built by hearing teams have "failed or receive mixed reception." — [Bragg et al. 2019](https://ar5iv.labs.arxiv.org/html/1908.08597)
- **Desai et al. 2024** (Deaf-led review of 101 papers) identify these biases:
  - The field is driven by what is "most convenient or perceived as important to hearing researchers."
  - It overfocuses on perceived communication barriers.
  - It uses non-representative datasets.
  - It uses annotations lacking linguistic detail.
  - It treats glosses "as an actual translation, rather than a context-dependent representation" (the "tyranny of glossing").
  - Many predictors built on gloss datasets claim to be accomplishing "sign language translation."
  Their recommendations: Deaf researchers should lead, token late-stage collaboration is not enough, researchers should write positionality statements, and design choices and trade-offs should be stated explicitly. — [Desai et al. 2024](https://arxiv.org/html/2403.02563v1) ([LREC-COLING 2024 workshop](https://aclanthology.org/2024.signlang-1.6))
- Desai et al. also describe Deaf users adapting their signing to suit AI as "a form of linguistic subordination to technology." — [Desai et al. 2024](https://arxiv.org/html/2403.02563v1)
- The WMT-SLT23 ethics statement says: "Hearing scientists should refrain from prescribing what sort of language technology should be accepted by deaf or hard-of-hearing individuals and should avoid claiming that their approach 'solves' any particular problem." Deaf people should ideally be included "not only at evaluation time but in the entire development cycle." It also notes that "deaf people do not read or write glosses." — [WMT-SLT23 Findings](https://aclanthology.org/2023.wmt-1.4)
- A related 2025 paper argues that AI language technologies risk eroding Deaf linguistic rights. — [Deaf in AI, arXiv:2505.02519](https://arxiv.org/pdf/2505.02519)

### Inferences
- **Framing:** describe the service as "English → PSL gloss sequence (an intermediate linguistic notation)". Do not call it "translation to PSL", and do not market it as an accessibility replacement for interpreters.
- **Documentation:** add a model card or README section that states:
  - the gloss conventions;
  - the known information loss (non-manuals, space, classifiers);
  - the phenomena covered and not covered, with per-phenomenon scores;
  - who validated the outputs;
  - the regional variety targeted;
  - the developer's positionality.
- **Engagement:** contact Pakistani Deaf organisations or PSL resource centres early, and offer co-authorship or credit and payment to Deaf contributors.

### Gaps
- I did not find PSL- or Pakistan-specific Deaf-community guidance on sign language technology.

## Q4. Software design for rule-based and hybrid translation services

### Takeaway
Treat grammar rules and the lexicon as versioned data (YAML/JSON) validated by a schema, with each rule tied to the challenge-set phenomena it serves. Pin spaCy and its model by exact wheel. Make the pipeline a pure function of (input, rules version, model version). Guard it with golden/snapshot tests (for example syrupy) plus phenomenon-tagged unit tests, so every output change shows up as a reviewable diff.

### Cited Findings
- Prior English→PSL work expressed its transfer grammar formally, as a CFG, and used it both for translation and to validate output. — [Cognitive Computation 2020](https://unpaywall.org/10.1007%2FS12559-020-09731-7)
- spaCy says "All pipeline packages are versioned and specify their spaCy dependency," which "lets you specify exact version requirements." Models can be added to `requirements.txt` as package names or direct wheel URLs, and "Installing the wheel is usually more efficient." — [spaCy docs: Models & Languages](https://spacy.io/usage/models)
- en_core_web_sm 3.7.1 declares `spacy>=3.7.2,<3.8.0`, so the spaCy pin must fall inside the model's range. — [spaCy model requirements on HF](https://huggingface.co/spacy/en_core_web_trf/blob/main/requirements.txt) / [spacy models](https://spacy.io/models)
- **Practical pitfalls (forum and issue reports, not official guidance):**
  - Pinning `spacy==X` does not install the matching model.
  - `en_core_web_sm==X` is not on PyPI ("No matching distribution found").
  - Direct-URL requirements can break lock/constraint generation in Docker builds.
  — [Streamlit forum](https://discuss.streamlit.io/t/no-matching-distribution-found-for-en-core-web-sm-3-0-0/12371); [spaCy issue #13293](https://www.github.com/explosion/spaCy/issues/13293)
- **Syrupy:**
  - Tests fail until a snapshot exists.
  - `pytest --snapshot-update` writes snapshots and deletes unused ones (`--snapshot-no-cleanup` keeps them).
  - Snapshots live in `__snapshots__/` and should be committed.
  - `-m` narrows updates, and `--snapshot-details` reports what changed.
  - Syrupy 5.x requires Python ≥3.10 and pytest ≥8.
  — [syrupy on PyPI](https://pypi.org/project/syrupy/); [syrupy GitHub](https://github.com/syrupy-project/syrupy); [Simon Willison TIL](https://til.simonwillison.net/pytest/syrupy)
- CheckList MFTs are explicitly "inspired by software unit tests", which maps directly onto phenomenon-tagged unit tests. — [Ribeiro et al. 2020](https://ar5iv.labs.arxiv.org/html/2005.04118)
- Bragg et al. call for annotation-support software and standardisation "to help control quality." — [Bragg et al. 2019](https://ar5iv.labs.arxiv.org/html/1908.08597)

### Inferences
- **Concrete layout:**
  - `rules/*.yaml`: each rule has `id`, `phenomenon`, `pattern` (dependency or POS conditions), `action`, `examples`, `source` (for example "Zeshan 2000 p.X" or "signer review 2026-11"), and `since_version`.
  - `lexicon/psl_lexicon.csv`: English lemma → gloss ID, with sense notes, variants and region.
  - `gloss_conventions.md`.
  - A JSON Schema that is checked in CI.
  - A `RULESET_VERSION` hash stored in every API response alongside the spaCy and model versions.
- **Determinism:**
  - Make rule application order explicit, and use no set or dict iteration over unordered data.
  - Normalise Unicode and whitespace.
  - Disable unused spaCy components.
  - Return a `trace` listing the rule IDs fired, which also makes debugging possible.
- **Tests:**
  1. Per-rule example tests, generated from the `examples` field in YAML.
  2. A phenomenon challenge suite, with pass rates reported per bucket.
  3. A syrupy snapshot of the full gold-set output, so any change produces a diff that is reviewed in the PR.
  4. A metric regression check: fail CI if chrF or per-phenomenon pass rate drops by more than a threshold.
- **Environment:** pin with a lock tool (uv or pip-tools) plus the model wheel URL with its hash. Record `spacy info` output in CI artifacts. Re-generate snapshots only when deliberately upgrading spaCy, because parser changes alter POS and dependency output and so alter the rules' behaviour.

### Gaps
- I did not locate official spaCy guidance on `spacy validate` or hash-pinning, or an engineering write-up specifically about snapshot testing rule-based MT pipelines. The recommendations above are synthesis.

## Q5. If an LLM component is used, how do you make it reproducible and how do you evaluate it?

### Takeaway
Temperature 0 does not guarantee identical outputs on hosted APIs, because inference servers are not batch-invariant and numerics vary across hardware. For reproducibility, pin a dated model snapshot, record the full prompt and parameters, and cache responses keyed on (model, prompt hash, params). Treat the cache, not the API, as the source of truth for tests. Evaluate the LLM on the same human-validated gold and challenge sets, never against the rule-based system's output as a reference.

### Cited Findings
- "setting the decoding temperature to T=0 (greedy decoding) ensures determinism" is a common assumption, but "output variability persists under nominally deterministic settings." — [arXiv:2604.22411](https://arxiv.org/html/2604.22411v1)
- Thinking Machines Lab argue that user-visible nondeterminism comes mainly from inference servers not being batch-invariant. In their test, Qwen3-235B sent the same prompt 1,000 times at T=0 gave 80 unique completions; batch-invariant kernels in vLLM fixed this. This is reported via secondary summaries; I did not read the original post. — [OpenAI community thread](https://community.openai.com/t/defeating-nondeterminism-in-llm-inference/1358623); [summary](https://dev.to/ji_ai/why-temperature0-still-gives-different-answers-batch-invariance-49h)
- Changing GPU count, batch size or hardware gives "significantly different outputs ... even if the same random seed and greedy decoding are used." — [Understanding and Mitigating Numerical Sources of Nondeterminism, arXiv:2506.09501](https://arxiv.org/html/2506.09501v2)
- **Cautionary example:** İnan et al. 2024 used gpt-3.5-turbo at temperature=1 for ASL gloss. They found "LLMs generate more diverse translations, while rule-based heuristics have higher accuracy," and manually post-corrected LLM glosses with rule-based heuristics, restricting outputs to glosses in their video dictionary. — [İnan et al. 2024](https://arxiv.org/pdf/2410.14026)
- Recent low-resource gloss work uses LLMs mainly to generate synthetic data seeded from small manually-labelled gloss sets, for example for Bangla. — [arXiv:2504.02293](https://arxiv.org/html/2504.02293); [AACL 2026 short](https://aclanthology.org/2026.aacl-short.11.pdf)
- Desai et al. found no paper that "provided a quantitative analysis of potential biases from pre-training." — [Desai et al. 2024](https://arxiv.org/html/2403.02563v1)

### Inferences
- **Reproducibility checklist:**
  - Use a dated model ID, never an alias like "latest".
  - Set temperature to 0, plus a seed if the provider supports one.
  - Use structured or JSON output constrained to the lexicon's gloss IDs.
  - Store the prompt template in the repo with a version.
  - Use a response cache keyed on sha256(model+prompt+params), stored as JSONL and committed for the gold set.
  - Log the model ID and prompt version in each API response.
  - In CI, replay from the cache and do not call the live API.
  - Periodically run a "drift check" that re-queries the live API and diffs against the cache.
- **Constrain the LLM:** keep the LLM bounded. Use it for paraphrase or simplification of English before rules, or for proposing candidates that are validated against the lexicon and grammar. Do not let it emit free gloss text. This keeps outputs inside known PSL signs, as İnan et al. did with their dictionary check.
- **Evaluation:**
  - Run several samples per input and report the variance.
  - Report per-phenomenon pass rates against signer-validated references.
  - Use rule-based vs. LLM agreement only as a diagnostic, not as accuracy.
  - Any LLM-as-judge must first be checked against human ratings on a subset.

### Gaps
- I found no study of LLM-as-judge reliability for gloss output.
- I found no provider-documented guarantee of determinism. Current provider seed and snapshot policies were not checked in this research and should be verified for whichever API is used.
