# Computational Methods for Spoken-Language Text → Sign-Language Gloss Translation (PSL focus, 2018–2026)

Notes for the English→PSL gloss service architecture decision. Metrics are given exactly as the sources reported them, with the dataset named. BLEU scales differ between papers: some use 0–1 and some 0–100, and papers compute BLEU differently. Do not compare numbers across rows unless they share a dataset and setup.

## Q1. PSL/Urdu-specific text→PSL gloss/sign systems: methods, evaluation, scores

### Takeaway
PSL text-to-sign work falls into three groups:
- **Transfer/rule-based avatar systems** (HamNoSys/SiGML): Sign4PSL 2022, PakParse, and a 2015 UMT thesis.
- **A few neural MT efforts:** a Springer multi-stack RNN trained on about 50k sentences, a UMT thesis on about 87k sentences comparing RNN and Transformer, and a reported BART/T5 model transfer-learned from ASL.
- **Lexical resources:** PSL SignBank.

I could not verify any published PSL BLEU/WER numbers from full text. PSL has no public, standard, human-annotated text–gloss benchmark.

### Cited Findings
- **Farooq et al. (2023), Springer (Neural Computing & Applications, DOI 10.1007/s00521-023-08424-0):** "A multi-stack RNN-based neural machine translation model for English to Pakistan sign language translation". The authors describe an "improved and novel multi-stack RNN-based NMT model", with experiments on "a sizeable translation corpus comprising of nearly 50,000 sentences for Pakistan Sign Language (PSL)". The search snippet showed no BLEU figures, and the full-text host (libmast.utm.my) refused the connection. — [UTM record](https://libmast.utm.my/Record/utm.eprints-106029); [Unpaywall DOI](https://unpaywall.org/10.1007%2FS00521-023-08424-0)
- **UMT Lahore thesis**, "A neural machine translation pipeline for translation of English based sentences to Pakistan sign language sentences". It reports a PSL dataset of about 87K sentences and compares RNN and Transformer, concluding that the "Transformer shows slightly better results". The repository page did not render, so the scores are unverified. — [UMT eScholar](https://escholar.umt.edu.pk/items/45fdb3e9-aacc-4f21-87c4-f33ce368f3a8)
- **English-to-PSL gloss NMT with BART and T5:** One indexed paper describes this, claiming the "first open-source English-to-PSL sentence-level dataset", with models first trained on ASL and then transfer-learned to PSL. I saw this only in a search-result summary. The exact paper and its scores are unverified. — [ResearchGate (Speak Pakistan listing)](https://www.researchgate.net/publication/351824079_Speak_Pakistan_Challenges_in_Developing_Pakistan_Sign_Language_using_Information_Technology)
- **PakParse:** "Machine Translation from Text to Pakistan Sign Language for Effective Communication with Deaf People". It accepts English or Urdu input, drives a 3D avatar, and compares gloss text with HamNoSys/SiGML output. I did not access the full text. — [ResearchGate](https://www.researchgate.net/publication/370038854_PakParse_Machine_Translation_from_Text_to_Pakistan_Sign_Language_for_Effective_Communication_with_Deaf_People)
- **Sign4PSL (Sanaullah et al., Computers, Materials & Continua, 2022):** It converts English text to PSL through sign notation (HamNoSys/SiGML) and renders the signs on a virtual avatar. Evaluation was a user study with deaf students at special-education schools in Multan, not a BLEU benchmark. — [CMC html](https://www.techscience.com/cmc/v70n2/44635/html); [PDF](https://file.techscience.com/ueditor/files/cmc/TSP_CMC_70-2/TSP_CMC_19420/TSP_CMC_19420.pdf)
- **"Text to Pakistan sign language automation" (UMT thesis, 2015):** This is a transfer-based (grammar-transfer) English→PSL system, chosen because transfer "also checks the grammar of the output". It uses HamNoSys/SiGML, which can capture non-manual features. — [UMT eScholar](https://escholar.umt.edu.pk/handle/123456789/19170)
- **PSL SignBank:** A multimodal machine-readable dictionary. Each sign has an English word, an Urdu translation, HamNoSys, a signer video and an SiGML avatar animation. It supports only English/Urdu→PSL. The authors compare avatar output with human video and report HamNoSys at about 1 KB per sign against about 1 MB for video. — [ResearchGate](https://www.researchgate.net/publication/403465359_PSL_SignBank_A_Multimodal_Machine_Readable_Dictionary_for_Pakistan_Sign_Language); [CORE](https://core.ac.uk/outputs/739512648)
- **"Speak Pakistan":** A paper on the challenges of building PSL resources with IT. Sources note a scarcity of public PSL data and of standardised machine-readable PSL resources. — [ResearchGate](https://www.researchgate.net/publication/351824079_Speak_Pakistan_Challenges_in_Developing_Pakistan_Sign_Language_using_Information_Technology)
- **Recognition-side datasets** (sign→text, useful mainly for lexicon and fingerspelling assets): UAlpha40, an Urdu-alphabet PSL fingerspelling dataset. The GitHub project SignSpeak runs a gloss→Urdu/English pipeline using WLPSL (word-level PSL) and UAlpha40. — [UAlpha40 (PMC)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11848795/); [SignSpeak repo](https://github.com/AliHassaanDev/SignSpeak)

### Inferences
- The reported PSL corpora (about 50k and about 87k sentences) are large for a sign language. They are most likely partly rule-generated or translated, as ASLG-PC12 is. If so, BLEU on them measures how well a model reproduces the generating rules, not real PSL quality. This should be checked before reusing or comparing against them.
- No PSL paper I found uses LLM prompting or retrieval-augmented generation, so the new service would be novel in the PSL context.
- Earlier PSL systems were evaluated with user studies or manual checks, so a small human-validated test set (a few hundred sentences checked by PSL signers) would be a real contribution.

### Gaps
- I could not find BLEU, WER or ROUGE values for any PSL text→gloss system. Farooq et al. 2023 was unreachable, the UMT thesis page did not render, and I saw the BART/T5 PSL paper only in a search summary.
- Whether the 50k and 87k PSL corpora are public, and how they were built (human or rule-generated), is unknown.
- I found no Urdu→PSL neural system with reported metrics.

## Q2. Indian Sign Language (ISL) text-to-gloss: dependency-parse rule systems and neural/LLM approaches

### Takeaway
ISL text-to-gloss is dominated by rule-based grammar transfer: parse, reorder to SOV, drop stop-words, lemmatise, move wh-words to the end, then look up words with WordNet synonym fallback. This is the same design as the 2022 project. These systems are usually evaluated manually on small sets rather than with BLEU.

### Cited Findings
- **Ghosh & Mamidi (ICON 2022), "English To Indian Sign Language: Rule-Based Translation System Along With Multi-Word Expressions and Synonym Substitution":**
  - Parsing uses Stanza (Stanford NLP) in a pipeline of pre-processing, grammar-transfer rules and post-processing.
  - Dependency-role-based reordering. Negations are moved by pick-and-place. The wh-word is picked and placed at the end of the sentence (for example "YOU HOMEWORK DO WHAT").
  - Stop-words are removed and the remaining tokens are converted to root forms.
  - Multi-word expressions are detected.
  - The system builds on Sugandhi et al. (2020).

  — [ACL Anthology](https://aclanthology.org/2022.icon-main.17)
- **Same paper, lexicon coverage:** If a token is not in the video database, English WordNet is searched for a synonym with the same POS that is in the dictionary. If none is found, "that sentence cannot be translated". The authors mention fingerspelling as a possible fallback, but say it "does not give accurate results always". — [ACL Anthology](https://aclanthology.org/2022.icon-main.17)
- **Same paper, evaluation:** The authors ran 741 Simple-Wiki sentences of 5–9 words and evaluated them manually.
  - Table 1 lists 741 sentences checked, 304 with synonyms substituted, 24 with MWEs detected, and an accuracy figure of 95.8333. The extracted table layout does not make clear exactly what that figure measures.
  - 1368 words were substituted by synonyms across 1011 sentences.
  - Some substitutions were good (raise→lift, argument→debate). Others were not meaning-preserving (sword→steel, offend→break, say→state).

  No BLEU was reported. — [ACL Anthology PDF](https://aclanthology.org/2022.icon-main.17)
- **Ghosh's IIIT Hyderabad master's thesis (2023):** It extends this work as "machine translation into ISL gloss using dependency parsing", with MWE detection and synonym substitution. — [IIIT publication page](https://web2py.iiit.ac.in/research_centres/publications/view_publication/mastersthesis/1310)
- **"English to Indian Sign Language Gloss Conversion Using a Rule-Based Approach" (2022):** It uses a constituency parse tree, not a dependency parse, for grammatical transformation. — [AMiner](https://www.aminer.cn/pub/63384f3290e50fcafd4fff11/english-to-indian-sign-language-gloss-conversion-using-a-rule-based-approach)
- **Hindi→ISL rule system (slide deck, lower-reliability source):** It uses dependency parsing with 153 translation rules and reports that rule-based beat statistical MT. BLEU is named as a metric but no scores were visible. — [Scribd](https://www.scribd.com/presentation/863262407/Project-Update)

### Inferences
- Dependency parsing with Stanza or spaCy, SOV reordering, stop-word dropping, lemmatisation and WordNet synonym fallback is a well-established design that can be published. Its known failure modes are:
  - WordNet synonyms that change the meaning (sense ambiguity)
  - long or complex sentences
  - no gold reference to compute BLEU against

  Adding embedding-based or contextual sense selection would directly address the first failure.

### Gaps
- I did not retrieve neural or LLM ISL text-to-gloss papers with metrics (for example the ISLTranslate dataset, which goes in the sign→text direction, or recent ISL LLM work). The report writer should treat ISL neural results as not covered here.

## Q3. General text-to-gloss: transformers on PHOENIX-2014T and ASLG-PC12, augmentation, low-resource, back-translation

### Takeaway
On real data (PHOENIX-2014T, German→DGS), text-to-gloss BLEU-4 is low: about 15 for the Stoll et al. 2018 RNN, and only 5.1 for a plain transformer in a student replication. On ASLG-PC12, a synthetic rule-generated corpus, the same transformer scores about 90 BLEU-4, which mainly shows that ASLG-PC12 is easy and not representative. Data augmentation (rule-based pseudo-gloss, back-translation, paraphrasing), multilingual training and pretrained seq2seq models (mBART/T5) give modest gains in low-resource settings.

### Cited Findings
- **PHOENIX-14T text→gloss, Stoll et al. (2018), RNN:** BLEU-1 50.67, BLEU-2 32.25, BLEU-3 21.54, BLEU-4 15.26. The gloss→text baselines on the same data are Camgoz et al. (2020) at BLEU-4 24.54 and Yin & Read (2020) at BLEU-4 24.90. — [Babbitt & Mansueto, Stanford CS224N project (2024), Table 2](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1244/final-projects/JennaSaraMansuetoLukeCBabbitt.pdf)
- **Same project, basic transformer text→gloss (sacrebleu):**

  | Dataset | Corpus BLEU | BLEU-1 | BLEU-4 |
  |---|---|---|---|
  | PHOENIX-14T | 11.89 | 60.3 | 5.1 |
  | ASLG-PC12 | 93.5 | 98.0 | 90.0 |

  On PHOENIX the transformer "struggles to correctly model DGS syntax relative to the RNN-based model". Adding en/ASL data (multilingual training) raised PHOENIX corpus BLEU from 11.89 to 14.35 (BLEU-4 5.1 to 5.2). Adding POS tags did not help. — [Stanford CS224N project](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1244/final-projects/JennaSaraMansuetoLukeCBabbitt.pdf)
- **ASLG-PC12 limitations:** The corpus is derived from Project Gutenberg English text "converted into ASL glosses using a rule-based methodology". It has 81,126 training pairs, 7,324 unique signs and 7,820 unique spoken words, and "as it is a synthetic dataset, it may be a simpler dataset for translation tasks". — [Stanford CS224N project](https://web.stanford.edu/class/archive/cs/cs224n/cs224n.1244/final-projects/JennaSaraMansuetoLukeCBabbitt.pdf)
- **Moryossef, Yin, Neubig & Goldberg (AT4SSL @ MT Summit 2021), "Data Augmentation for Sign Language Gloss Translation":** Two rule-based heuristics build pseudo-parallel gloss–text data from monolingual spoken-language text, one exploiting lexical overlap and one addressing syntactic divergence. Pretraining on this data improved ASL→English by up to 3.14 BLEU and DGS→German by up to 2.20 BLEU (gloss→text direction). — [ACL Anthology](https://aclanthology.org/2021.mtsummit-at4ssl.1); [arXiv](https://arxiv.org/abs/2105.07476)
- **arXiv 2304.10844 (2023), "Better Sign Language Translation with Monolingual Data":** A "simple and efficient rule transformation method" turns large monolingual text into pseudo-glosses. The authors report SOTA results on PHOENIX-2014T and ASLG-PC12. Exact figures were not retrieved from the abstract. — [arXiv](https://arxiv.org/abs/2304.10844)
- **Kermani, Irani & Metsis (WSLP 2025), "Finetuning Pre-trained Language Models for Bidirectional Sign Language Gloss to Text Translation":** They fine-tune T5, Flan-T5, mBART and Llama for gloss↔text, with paraphrasing and back-translation augmentation and a loss for gloss ambiguity. Data is RWTH-PHOENIX-14T, SIGNUM and ASLG-PC12. They report that fine-tuning PLMs is "a more effective and data-efficient paradigm". — [ACL Anthology](https://aclanthology.org/2025.wslp-main.11)
- **Moryossef et al. (2023), "An Open-Source Gloss-Based Baseline for Spoken to Signed Language Translation" (AT4SSL 2023):** Text-to-gloss combines a lemmatiser, a rule-based reordering-and-dropping component and an NMT system. Gloss→pose uses a sign lexicon of skeletal poses, which are stitched together. It targets German→DSGS, French→LSF-CH and Italian→LIS-CH. — [arXiv 2305.17714](https://arxiv.org/abs/2305.17714)

### Inferences
- Because ASLG-PC12 is generated by rules, a high BLEU on it, or on any similarly built PSL corpus, mostly measures rule reproduction. A PSL corpus produced by the 2022 rule engine would have the same flaw if used both to train and to evaluate a neural model.
- For PSL the best-supported recipe has two parts. First, use the rule engine to generate pseudo-parallel pretraining data, following Moryossef 2021. Second, fine-tune a pretrained seq2seq model (mBART/T5, following Kermani 2025) on a small human-verified set.

### Gaps
- Saunders et al. (Progressive Transformers, 2020) and other text→gloss PHOENIX numbers were not retrieved from primary sources here.
- Exact back-translation gains for text→gloss (as opposed to gloss→text) were not extracted.

## Q4. LLM approaches (2023–2026) and community critique of gloss

### Takeaway
LLM few-shot prompting is now competitive with or better than fine-tuned seq2seq models for low-resource text-to-gloss:
- GPT-5.4 few-shot gives BLEU 39.26 on Bangla (BdSL), against 34.81 for fine-tuned mBART.
- GPT-4o few-shot gives BLEU-4 0.276 on ASLLRP.
- On K-RSL, BLEU-4 ranges from 0.008 to 0.265 depending on model and text type.

Vocabulary restriction helped. Adding grammar rules to the prompt generally did not. Human evaluation ranks models differently from BLEU, because gloss conventions vary.

### Cited Findings
- **Zhang et al. (CHI 2025), "Towards AI-driven Sign Language Generation with Non-manual Markers":**
  - Model and data: GPT-4o (gpt-4o-2024-05-13) with in-context few-shot prompting on ASLLRP. After cleaning there were 1,843 English sentence–gloss pairs and 3,915 word–gloss pairs, split 80/20. 43 OOV words were fingerspelled.
  - Setup: examples were randomly chosen, not retrieved. "Multi-prompting" batches were used because of context limits. Output was restricted to the dictionary vocabulary.
  - Best configuration (1,474 examples, preprocessing and vocabulary restriction on, no grammar rules): BLEU-1 0.556, BLEU-4 0.276, ROUGE-L 0.664, METEOR 0.560, chrF 0.549, TER 0.526.
  - ASL grammar rules in the prompt "generally did not improve results".

  — [arXiv html](https://arxiv.org/html/2502.05661); [ACM DL](https://dl.acm.org/doi/full/10.1145/3706598.3713855)
- **Same paper, RAG variant:** A search summary of the author PDF reported BLEU-4 0.279 for a retrieval-augmented experiment. I did not verify this in the full text. — [author PDF](https://micohan.github.io/assets/pdf/ASL_paper.pdf)
- **Bangla text-to-gloss benchmark ("Breaking the Silence", arXiv 2504.02293v3):**
  - Data: 1,000 hand-annotated training sentences, plus 4,000 synthetic pairs generated with GPT-4o via NVIDIA NeMo Data Designer, seeded from the manual data. In a 100-pair pilot, 74.75% were judged correct. The test set is 159 sentences built with a professional interpreter.
  - Results on that test set:

    | Model | Setup | BLEU | chrF | Human eval |
    |---|---|---|---|---|
    | GPT-5.4 | few-shot | 39.26 | 73.75 | 67.76% |
    | mBART-large (0.68B) | fine-tuned | 34.81 | 70.81 | 63.76% |
    | Qwen-3 8B | fine-tuned | 30.82 | 70.16 | 72.27% (best) |
    | MarianMT | fine-tuned | 7.11 | — | — |
    | Phi-4 | fine-tuned | 2.26 | — | — |

  - The authors attribute the gap between human ranking and BLEU to the lack of a standard BdSL gloss convention, and call for reference-free evaluation.

  — [arXiv](https://arxiv.org/html/2504.02293v3)
- **Kozhirbayev & Imashev (LREC 2026), "Evaluating LLMs for Text-to-Gloss Translation in Kazakh-Russian Sign Language: A Pilot Study":**
  - Models: GPT-4-turbo, Grok 3, DeepSeek-V3 and Gemini 2.0 Flash. Data: 250 Russian sentences with expert K-RSL glosses, plus fairytale paragraphs.
  - Short sentences: Gemini 2.0 Flash was best (METEOR 0.602, BLEU-4 0.265, BERTScore 0.895).
  - K-RSL word-order set: DeepSeek-V3 was best (METEOR 0.426, BLEU-4 0.135).
  - Fairytale paragraphs: DeepSeek-V3 again (METEOR 0.377, BLEU-4 0.073).
  - Overall BLEU-4 ranged from 0.008 to 0.265, with "robust conceptual equivalence" despite the low BLEU. WER ranged from 0.541 to 1.706.

  — [ACL Anthology PDF](https://aclanthology.org/2026.lrec-1.781.pdf)
- **Müller, Jiang, Moryossef, Rios & Ebling, "Considerations for meaningful sign language machine translation based on glosses"** (arXiv 2211.15464; published at ACL 2023): The limitations of glosses and of specific datasets are "not discussed transparently", and there is "no common standard for evaluation, especially regarding the exact method to compute BLEU". The paper makes four recommendations: awareness of gloss limitations, realistic datasets, stronger baselines and convincing evaluation. — [arXiv](https://arxiv.org/abs/2211.15464)
- **Gloss-free SLT with LLMs** is an active line of work, for example "Factorized Learning Assisted with LLM for Gloss-free SLT" (2024) and ViPo-MLLM (2026). It mostly addresses the sign→text direction. — [arXiv 2403.12556](https://arxiv.org/pdf/2403.12556); [arXiv 2607.03657](https://arxiv.org/pdf/2607.03657)

### Inferences
- For a PSL service with little parallel data, the strongest evidence supports a few-shot LLM with vocabulary-constrained output, using a PSL-validated example bank. Retrieving similar examples is likely to help, although the RAG evidence is weak. Putting grammar rules in the prompt may add little according to Zhang 2025, so examples matter more than rule text.
- Report several metrics (BLEU-4 via sacrebleu with a stated tokenisation, chrF, ROUGE-L, WER) plus human evaluation by PSL signers. This follows Müller et al. and the BdSL finding that BLEU and human rankings diverge.

### Gaps
- I did not fetch Yin et al. (2021), "Including Signed Languages in NLP" (ACL 2021). Its arguments (glosses lose spatial and non-manual information, and the need for Deaf community involvement) come from background knowledge and are not cited here.
- I found no published study of LLM fine-tuning (LoRA on Llama) specifically for text→gloss with PHOENIX numbers. Kermani 2025 is closest, but it covers bidirectional gloss↔text.
- I did not verify a Claude-specific text-to-gloss evaluation.

## Q5. Hybrid designs and lexicon-coverage handling; Q6. Practical tooling (spaCy, Stanza, sign.mt)

### Takeaway
The maintained open-source reference is `sign-language-processing/spoken-to-signed-translation` (MIT licence). It offers pluggable glossers (simple lemmatiser, spaCy lemmatiser, rules, NMT) and fingerspells unknown words by default with coverage statistics, which matches the hybrid design under consideration. For parsing, both Stanza (used by ICON 2022 ISL) and spaCy (used by spoken-to-signed) are in current use. Constraining output to the sign lexicon (the vocabulary restriction in Zhang 2025) plus a synonym or fingerspelling fallback is the standard coverage strategy.

### Cited Findings
- **`spoken-to-signed` (AT4SSL 2023), MIT licence:** A text→gloss→pose→video pipeline.
  - Glossers: `simple`, `spacylemma` ("more accurate but slower, and covers fewer languages"), `rules` (reorder and drop) and `nmt`.
  - Words missing from the lexicon "are fingerspelled letter-by-letter by default". `--disable-fingerspelling` skips them instead, and `--coverage-info` / `--coverage-stats` report how each token matched.
  - The lexicon comes from CSV or PostgreSQL. SignSuisse lexicons are provided, and WordNet-based lexicons for DGS and BSL are marked "Coming Soon".
  - Repo activity: 141 commits, 105 stars, no tagged releases. Some items are still TODO.

  — [GitHub](https://github.com/sign-language-processing/spoken-to-signed-translation)
- **Stanza for ISL rule-based gloss:** Ghosh & Mamidi used Stanza (Stanford NLP) for dependency parsing, with WordNet synonym lookup restricted to the same POS for lexicon coverage. — [ACL Anthology](https://aclanthology.org/2022.icon-main.17)
- **Vocabulary-constrained LLM output:** Restricting output to the word–gloss dictionary was part of the best GPT-4o configuration, with OOV words fingerspelled. — [arXiv 2502.05661](https://arxiv.org/html/2502.05661)
- **Hybrid rule and NMT:** Moryossef et al. 2023 combine a lemmatiser, rules and NMT in one text-to-gloss system, and Moryossef et al. 2021 use rules to synthesise training data for neural models. — [arXiv 2305.17714](https://arxiv.org/abs/2305.17714); [ACL Anthology](https://aclanthology.org/2021.mtsummit-at4ssl.1)
- **Synthetic data from LLMs plus rules:** In BdSL, GPT-4o-generated pairs (74.75% judged correct in the pilot) expanded 1k manual pairs to 5k. — [arXiv 2504.02293](https://arxiv.org/html/2504.02293v3)
- **Real-time multilingual sign language processing:** A thesis covering the sign.mt / Moryossef pipeline ecosystem. I did not fetch it. — [arXiv 2412.01991](https://arxiv.org/pdf/2412.01991)

### Inferences
- A suitable architecture would be:
  1. A spaCy or Stanza parse for features and a rule baseline (the existing 2022 code path).
  2. An LLM, or a fine-tuned mBART/T5, generating gloss with in-context PSL examples.
  3. A constrained post-processor that maps each output token to the PSL lexicon. The mapping order would be exact match, then lemma, then contextual embedding or WordNet nearest-sign with a same-POS check and a similarity threshold, then fingerspelling with Urdu or English letters.
  4. Coverage statistics logged per request, as `spoken-to-signed` does.

  Using embeddings or context for the synonym step addresses the WordNet sense errors documented in ICON 2022.
- spaCy and Stanza both remain viable. spaCy is faster and production-oriented, and Stanza's UD parses are often more accurate. I found no 2025–2026 head-to-head for this task.

### Gaps
- I found no source directly comparing spaCy and Stanza accuracy or speed for gloss rule engines, and no confirmation of current maintenance or release activity for either in 2025–2026.
- I did not verify sign.mt's `sign/translate` text-to-gloss internals or the research.sign.mt survey content.
- I found no maintained PSL-specific open-source text-to-gloss library.
