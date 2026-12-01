# PSL Datasets, Corpora and Lexicons for English/Urdu Text → PSL Gloss

Research date: 2026-12-01. About 22 tool calls in total. Several primary PDFs could not be fetched: ResearchGate and CORE returned 403, the IEEE Access full text was blocked, and the ProPakistani 2026 article also returned 403. Claims that rest only on search-engine snippets are marked "(snippet)".

## Summary inventory table

| # | Resource | Creator | Year | Size | Modality | Sentences? | Parallel En/Ur text? | License / availability | Paper |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Farooq et al. word-level + sentence-level PSL parallel corpus | Uzma Farooq, M.S. Mohd Rahim, N.S. Khan, S. Rasheed, Adnan Abid (UTM Malaysia / UMT Lahore) | 2021 | ~700 words (videos + HamNoSys); >8,000 sentences "for different tenses" | Video, HamNoSys, sentence-level translation corpus | Yes | English (sentence-level); Urdu unclear | **No public download found**; license unknown | IEEE Access 2021, doi:10.1109/ACCESS.2021.3091433 |
| 2 | Farooq et al. English→PSL NMT corpus | Farooq, Mohd Rahim, Abid | 2023 | ~50,000 sentences | Text (English ↔ PSL target representation, format unverified) | Yes | English | **Not publicly available as far as I found**; license unknown | Neural Computing & Applications 35:13225–13238 (2023), doi:10.1007/s00521-023-08424-0 |
| 3 | sign-language-translator (SLT) datasets, `pk-hfad-1` | Mudassar Iqbal; videos from Hamza Foundation Academy for the Deaf, Lahore | 2023–2024 (active) | 776 dictionary signs; **13 real sentences**; 1 synthetic sentence | Video (MP4), MediaPipe landmarks (CSV), gloss + text JSON | Yes, but very few | **Yes**: en, ur, Romanized Urdu; dictionary tokens also hi (some ar, de, es, fr, ja, ru, zh) | **CC BY 4.0**, GitHub `sign-language-translator/sign-language-datasets`; HF `sltAI` | No paper ("stay tuned"); PyPI `sign-language-translator` |
| 4 | PSL SignBank | Khan et al. | 2026 (Mar) | 300 words | English word + Urdu translation + HamNoSys + signer video + SiGML avatar | No (a sentence corpus is described as future work) | Yes (word level, En + Ur) | Release not confirmed; license unknown | VFAST Trans. Software Eng. 14(1), 2026 |
| 5 | PSL dictionary / app (psl.org.pk) | FESF / Deaf Reach | 2014–present | "7,500+ words & resources" (site); press reports "5,000 signs"; a 1,000-sign basic book | Video + Urdu/English words + graphics | No (lexicon) | Word-level En + Ur | "All rights reserved"; no license; not machine-downloadable (web, app, DVD) | none |
| 6 | PkSLMNM | Sameena Javaid, Sumaira Rizvi (Bahria Univ. Karachi) | 2022 (data), 2023 (paper) | 100 signers; "7 basic affective expressions" | MP4 video, manual + non-manual | No | No | CC BY 4.0, Mendeley Data doi:10.17632/m3m9924p3v.2 (the Files section looked empty when fetched) | Computers, Materials & Continua 74(1), 2023 |
| 7 | PakParse dataset | (authors not verified) | 2023 | ~2,000 words | Text → HamNoSys/SiGML → avatar; "gloss text" mentioned | System handles sentences (rule-based) | En/Ur input | Not found as a download | ResearchGate 370038854 |
| 8 | CFG-based En/Ur → PSL system | Bilal (author not fully verified) | 2024 | Not stated | Rule-based (CFG) | Sentence structures/tenses | En/Ur | No dataset release found | IEEE ICICS 2024, doi:10.1109/ICICS63486.2024.10638303 |
| 9 | UAlpha40 | (Data in Brief authors) | 2025 | 40 Urdu alphabet signs (36 static, 4 dynamic) | Images/video | No | No | Mendeley Data 3pvnnckxyb (v1–v3) | Data in Brief 2025, PMC11848795 |
| 10 | PSL Urdu-alphabet image dataset | (PMC8076696 authors) | 2021 | Urdu alphabet hand configurations | Images | No | No | Published with paper | PMC8076696 |
| 11 | PSL-128 | (not verified) | 2025 | 9,068 clips, 128 isolated sign classes, 68 signers | Video (224×224 preprocessed) | No (isolated signs only) | No | Release mentioned; license not verified | (snippet only) |
| 12 | Bakhtyar12/Pakistani-Sign-Language (HF) | Bakhtiyar Saeed, QAU Islamabad (FYP "Sign Speakly") | 2025 | 104 MB; sample counts not stated | MediaPipe landmarks (30×225) | Has a "sentences" category (multi-sign gestures) | Labels are folder names; no text pairs shown | MIT, Hugging Face | FYP thesis |
| 13 | ZahraFatima756/Sign-language-sentence-recognition | Zahra Fatima (built on the SignSpeak FYP dataset) | ~2025 | "small" | Landmarks; sentences.csv maps sign sequences to Urdu sentences | Yes (small) | Urdu | GitHub; license not checked | none |
| 14 | Kaggle "Pakistan Sign Language Dataset (openPose)" | saadbutt321 | n/a | Not checked | OpenPose keypoints | Not checked | Not checked | Kaggle | — |

---

## Are there any parallel English↔PSL gloss or Urdu↔PSL gloss sentence corpora? How big are they?

### Takeaway
Two sizeable English→PSL sentence corpora are described in papers: about 8,000 sentences (IEEE Access 2021) and about 50,000 sentences (NCA 2023), both from the Farooq/Abid group at UMT Lahore and UTM Malaysia. I found no public download for either. The only openly licensed corpus that pairs PSL gloss with English and Urdu text is the sign-language-translator `pk-hfad-1` set. It is CC BY 4.0 but has only 13 real sentences and 1 synthetic sentence, plus a 776-entry dictionary.

### Cited Findings
- The IEEE Access 2021 paper "A Crowdsourcing-Based Framework for the Development and Validation of Machine Readable Parallel Corpus for Sign Languages" (Farooq, Mohd Rahim, Khan, Rasheed, Abid; doi:10.1109/ACCESS.2021.3091433) reports a word-level parallel corpus of the gestures of "almost 700 words" of PSL and "a sentence-level translation corpus comprising of more than 8000 sentences for different tenses" — [IEEE Xplore 9462917](https://ieeexplore.ieee.org/document/9462917/); [CORE PDF](https://core.ac.uk/download/511540245.pdf) (snippet; full text was blocked)
- "A multi-stack RNN-based neural machine translation model for English to Pakistan sign language translation" (Farooq, Mohd Rahim, Abid), Neural Comput. Appl. 35:13225–13238 (2023). Its experiments use "a sizeable translation corpus comprising of nearly 50,000 sentences for Pakistan Sign Language (PSL)", evaluated with BLEU and WER — [UTM eprints record](https://libmast.utm.my/Record/utm.eprints-106029); [DOI](https://doi.org/10.1007/S00521-023-08424-0)
- A third-party write-up reports the 50k-sentence NCA corpus scores as BLEU 0.83 and WER 0.17, and says its availability is not stated — [ahmad.design write-up](https://ahmad.design/writing/pakistan-sign-language-translation.html)
- Searches found no dataset download page or repository link for the Farooq corpora — [search summary of IEEE Access record](https://ieeexplore.ieee.org/document/9462917/)
- The earlier IJITEE paper by the same group (CC BY-NC-ND 4.0) describes the crowdsourcing pipeline: collect video gestures for the 500 most frequent words, review them, and write HamNoSys. Its pilot compiled "an average of 10 videos for 100 different daily used words". It describes Gloss, SignWriting and HamNoSys as candidate notations — [IJITEE PDF](https://www.ijitee.org/wp-content/uploads/papers/v9i5/E2975039520.pdf) (I read this full text myself)
- The SLT `parallel_texts/pk-sentence-mapping.json` is described as "sentences from pakistan sign language videos taught in hamza foundation academy for the deaf, lahore". I downloaded it on 2026-12-01 and it has **13 entries**. Each has `components` (sign-video IDs), `gloss` with `en` / `ur` / `latn-ur` (e.g. en gloss "your name what is", ur gloss "آپ کا نام کیا ہے"), and `translation` — [GitHub raw file](https://raw.githubusercontent.com/sign-language-translator/sign-language-datasets/main/parallel_texts/pk-sentence-mapping.json)
- `pk-synthetic-sentence-mapping.json` has 1 entry (gloss "me 1 apple give" / "مجھے 1 سیب دینا", with translations in 10 languages). The synthetic sentences are made by concatenating dictionary clips — [GitHub repo](https://github.com/sign-language-translator/sign-language-datasets)
- The SLT repo license is CC BY 4.0, and commercial use is allowed with attribution — [GitHub repo](https://github.com/sign-language-translator/sign-language-datasets)
- The PSL SignBank (2026) paper describes its sentence-level corpus, which would align English/Urdu sentences with PSL video plus HamNoSys/SiGML, as a planned step. I could not confirm a release — [VFAST PDF link](https://www.vfast.org/journals/index.php/VTSE/article/download/2246/1835) (snippet; the download returned HTML)
- The ZahraFatima756 GitHub prototype maps predicted sign sequences to Urdu sentences via `sentences.csv`, built on the small SignSpeak FYP dataset — [GitHub](https://github.com/ZahraFatima756/Sign-language-sentence-recognition)

### Inferences
- For an English/Urdu → PSL gloss project, the only immediately usable open parallel data is SLT's 13 sentences plus the 776 dictionary entries. That is enough for rule or lexicon lookup and a test set, not for training NMT.
- The 8k and 50k Farooq corpora are the only large text→PSL sentence corpora reported. Getting them would require contacting the authors (adnan.abid@umt.edu.pk and shafry@utm.my appear on the IJITEE paper). The 50k corpus is likely English-only on the source side, and its target format (gloss vs. HamNoSys) is unverified.
- Rule-based systems (PakParse 2023, CFG ICICS 2024) suggest that most Pakistani work generates PSL gloss with grammar rules rather than from parallel data. A synthetic rule-generated gloss corpus, augmented from a lexicon, is the realistic path.

### Gaps
- Exact format of the 8k and 50k corpora (gloss text? HamNoSys? Urdu side?). I could not read the full text because it was paywalled or blocked.
- Whether any Urdu↔PSL gloss corpus larger than 13 sentences is publicly released. I found none.

---

## Lexicons and dictionaries: how many signs, and are they machine-readable?

### Takeaway
The largest PSL lexicon is FESF/Deaf Reach's psl.org.pk ("7,500+ words & resources"; press reports say ~5,000 signs). It is not openly licensed and has no downloadable dataset. Machine-readable lexicons are small: SLT has 776 signs (CC BY 4.0, JSON + MP4 + landmarks), PSL SignBank has 300 words with HamNoSys, Farooq et al. have ~700 words with HamNoSys (not released), and PakParse has ~2,000 words (not released).

### Cited Findings
- psl.org.pk advertises "7,500+ words & resources", with entries in Urdu and English and graphics. It offers a PSL app on Google Play and the App Store. The footer says "All rights reserved", and the site states no license and offers no dataset download — [psl.org.pk](https://psl.org.pk/)
- Press coverage describes the FESF dictionary as documenting 5,000 signs. The Express Tribune describes "5,000 words in English and Urdu and their signs", and 1,000 basic signs were compiled in a free book — [The News](https://thenews.com.pk/print/58534-with-thousands-of-signs-deaf-no-longer-short-of-words); [Express Tribune](https://tribune.com.pk/story/826676/entertainment) (snippets)
- FESF documents its technology-based resources (PSL app, website, DVDs) in a PDF — [FESF resources PDF](https://fesf.org.pk/wp-content/uploads/2022/03/Technology-based-resources-for-digital-learning.pdf) (not opened)
- A third-party write-up describes the Deaf Reach PSL lexicon as 7,500 signs — [ahmad.design](https://ahmad.design/writing/pakistan-sign-language-translation.html)
- In the SLT dictionary, `pk-dictionary-mapping.json` has 776 entries, each with `label` (e.g. `pk-hfad-1_1`) and `token` in en/ur/hi. The vocabulary covers 1,591 English and 2,081 Urdu word tokens, and the 788 MP4s are in release v0.0.2. Landmark CSVs (MediaPipe) are in v0.0.4 — [GitHub repo](https://github.com/sign-language-translator/sign-language-datasets); [PyPI](https://pypi.org/project/sign-language-translator/)
- PSL SignBank (VFAST Transactions on Software Engineering 14(1), March 2026) covers 300 common English words. Each has an Urdu translation, HamNoSys, signer video, and SiGML avatar. The authors claim ~95% storage reduction vs. video — [CORE record](https://core.ac.uk/outputs/739512648); [ahmad.design](https://ahmad.design/writing/pakistan-sign-language-translation.html)
- A 2022 UMT Lahore thesis describes a HamNoSys-based PSL dictionary system convertible to SiGML — [UMT eScholar](https://escholar.umt.edu.pk/items/c47f7b60-79a9-46fc-a16c-0408e1fb78bc); there are also "Pakistan sign language (corpus)" records — [UMT eScholar](https://escholar.umt.edu.pk/items/2fb0fe2a-ef52-4ac8-87bf-b612437adbca) (pages did not render; snippet)
- PakParse's dataset includes ~2,000 regularly used words for avatar animation, with HamNoSys/SiGML — [ResearchGate](https://www.researchgate.net/publication/370038854_PakParse_Machine_Translation_from_Text_to_Pakistan_Sign_Language_for_Effective_Communication_with_Deaf_People) (snippet)
- Government: the Ministry of Federal Education and Professional Training / DGSE announced a move to standardize PSL nationally in 2026 — [ProPakistani, 23 Oct 2026](https://propakistani.pk/2026/10/23/pakistan-standardizes-sign-language/); [DGSE news](https://dgse.gov.pk/NewsDetail/NzBmNTYxMDEtYTcyYS00MWY3LWE1ZGYtMTc2MjY5NzhkODJj) (snippets; pages not fetched)

### Inferences
- For a text→gloss system, the vocabulary list (English/Urdu word → gloss ID) matters more than the videos. SLT's 776-entry JSON is the only openly licensed, ready-to-use one. The psl.org.pk word list could greatly expand coverage, but it would need permission from FESF.
- HamNoSys lexicons (SignBank, Farooq, PakParse) matter for the avatar stage rather than the text→gloss stage.

### Gaps
- Sabaq/Muse PSL resources: I did not research these and found no source in my searches.
- HEC resources: nothing found.
- What the 2026 government standardization produced (a dictionary? its size? a license?). The article was not accessible.
- Exact sign counts of the PSL mobile apps beyond the FESF figure.

---

## Video datasets: do any include sentence-level gloss annotations?

### Takeaway
The PSL video datasets are almost all isolated signs or alphabets: PkSLMNM, UAlpha40, the Urdu alphabet dataset, and PSL-128. None of them provides sentence-level gloss annotations, except the tiny SLT set (13 sentences with en/ur gloss) and small FYP landmark sets with sentence labels.

### Cited Findings
- PkSLMNM (Mendeley, v2, 26 Sep 2022, CC BY 4.0, Bahria Univ. Karachi) contains manual and non-manual MP4 videos. The page says "7 basic affective expressions performed by 100 healthy individuals". No sign or video counts and no sentence glosses are stated, and the Files section appeared empty when fetched — [Mendeley Data](https://data.mendeley.com/datasets/m3m9924p3v/2); paper: Javaid & Rizvi, CMC 74(1) 2023 — [TechScience](https://www.techscience.com/cmc/v74n1/49833/html)
- UAlpha40 (Data in Brief 2025) covers 40 Urdu alphabet signs (36 static, 4 dynamic) and is on Mendeley — [PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11848795/); [Mendeley](https://data.mendeley.com/datasets/3pvnnckxyb/3)
- The 2021 PSL Urdu-alphabet hand-configuration dataset — [PMC8076696](https://pmc.ncbi.nlm.nih.gov/articles/PMC8076696/)
- PSL-128 has 9,068 clips, 128 isolated sign classes and 68 signers, collected Sep–Dec 2025. It is isolated signs only — [ScholarBro listing](https://mail.scholarbro.com/p/99680-psl-128-a-multi-signer-pakistan-sign-language-video-dataset-224x224) (snippet; secondary aggregator)
- The Bakhtyar12 HF dataset (MIT) holds MediaPipe landmark sequences (30×225) in alphabet, word and sentence categories. No text translations are shown — [Hugging Face](https://huggingface.co/datasets/Bakhtyar12/Pakistani-Sign-Language)
- The Kaggle "Pakistan Sign Language Dataset (openPose)" exists — [Kaggle](https://www.kaggle.com/datasets/saadbutt321/pakistan-sign-language-dataset) (not inspected)

### Inferences
- The recognition datasets are of little direct use for text→gloss. At most they can serve as a source of gloss vocabulary labels.

### Gaps
- The number of word classes in PkSLMNM (stated in the CMC paper, which I did not open).
- The Kaggle dataset details.

---

## Do ISL resources (ISL-CSLTR, iSign, CISLR, ISLRTC) transfer usefully to PSL?

### Takeaway
Linguistically, ISL and PSL are often treated as one language (Indo-Pakistani SL). Zeshan found identical grammar and only small vocabulary differences between Karachi and Delhi. ISL resources are therefore plausibly useful for grammar and word order, but less so for the lexicon. However, the largest ISL corpus (iSign, 118k pairs) has no sentence-level glosses, so it does not provide English→gloss training pairs.

### Cited Findings
- Zeshan (2000) compared Karachi and New Delhi signing and concluded the grammar was identical, with only small vocabulary differences. Woodward (1993) used word lists to argue that the India, Pakistan and Nepal varieties are related — [Wikipedia: Indo-Pakistani Sign Language](https://en.wikipedia.org/wiki/Indo-Pakistani_Sign_Language); [Sign Language Studies (Muse)](https://muse.jhu.edu/article/506897/summary); Zeshan, *Sign Language in Indo-Pakistan* (John Benjamins 2000, doi:10.1075/z.101) via [ahmad.design](https://ahmad.design/writing/pakistan-sign-language-translation.html)
- iSign (2024) has 118,228 ISL-English video–sentence/phrase pairs, ~40k vocabulary items and 252 hours. Sources are ISLRTC, ISH News and DEF on YouTube. **No sentence-level gloss annotations**: the authors call gloss annotation at that scale "infeasible". The dataset license is not stated (research use, with channel permission). Downloads are at exploration-lab.github.io/iSign — [arXiv 2407.05404](https://arxiv.org/html/2407.05404v1)
- CISLR has 4,765 words, 7,050 videos and 71 signers, isolated signs only. INCLUDE has 263 words and 4,287 videos. ISL-CSLRT has 186 words, 700 videos and 7 signers, and iSign Table 2 lists 100 sentences for it. Sources disagree on ISL-CSLRT's word count (186 vs. 100) — [arXiv 2407.05404](https://arxiv.org/html/2407.05404v1)
- ISLRTC is a Government of India initiative whose videos are part of iSign — [arXiv 2407.05404](https://arxiv.org/html/2407.05404v1)

### Inferences
- ISL-CSLRT's ~100 sentences have sentence-level labels that could serve as structural templates. Because the grammar is shared, ISL gloss word order (e.g., SOV, wh-final) is likely applicable to PSL gloss generation, but lexical items need PSL-specific checking.
- iSign's English text side is not useful for gloss supervision without gloss annotation.

### Gaps
- No quantitative ISL–PSL lexical-similarity figure was found.
- ISLRTC dictionary size and license were not checked.

---

## Have any Urdu text → PSL datasets been published in 2023–2026?

### Takeaway
There is some 2023–2026 activity, but no large public Urdu→PSL gloss dataset. The items are: NCA 2023 (50k sentences, English-side, not released); PakParse 2023 (~2,000 words, En/Ur input, rule-based); SLT (2023–24, CC BY 4.0, 13 Urdu/English gloss sentences + 776 signs); IEEE ICICS 2024 (a CFG En/Ur→PSL system, no data release found); and PSL SignBank 2026 (300 words En+Ur+HamNoSys, sentence corpus planned). Recognition datasets (UAlpha40 2025, PSL-128 2025, HF FYP sets 2025) do not provide text→gloss pairs.

### Cited Findings
- ICICS 2024: "Context Free Grammar (CFG)-based English/Urdu Translation System from Video & Audio to Pakistan Sign Language (PSL) Gestures", doi:10.1109/ICICS63486.2024.10638303. It reports 95.58% accuracy on sentence structures and 93.98% on tenses. The dataset size is not stated — [ahmad.design](https://ahmad.design/writing/pakistan-sign-language-translation.html) (secondary; IEEE page not fetched)
- PakParse (2023) takes English/Urdu text, outputs a 3D avatar, and uses a ~2,000-word dataset — [ResearchGate](https://www.researchgate.net/publication/370038854_PakParse_Machine_Translation_from_Text_to_Pakistan_Sign_Language_for_Effective_Communication_with_Deaf_People) (snippet)
- The SLT PyPI package provides a rule-based Urdu→PSL pipeline with a 776-sign PSL dataset. It is Apache 2.0 (code) and has no paper — [PyPI](https://pypi.org/project/sign-language-translator/)
- A Punjab University paper states that no formal grammar exists for PSL — [PU journal](https://pu.edu.pk/images/journal/csas/PDF/24%20Nabeel%20Sabir_30_2.pdf) (snippet); a related roadmap paper — [PU journal](https://pu.edu.pk/images/journal/csas/PDF/9_v33_2_18.pdf) (not opened)

### Inferences
- Any FYP-scale Urdu/English→PSL gloss system will likely need to build its own parallel corpus. The practical approach is to seed it from the SLT dictionary and sentences, apply rule-based gloss generation (following PakParse, CFG ICICS 2024, and Zeshan's grammar), and request the Farooq 8k/50k corpora from the authors.

### Gaps
- Whether the ICICS 2024 or PakParse data were ever released. I found no evidence that they were.
- Possible 2025–2026 Urdu→PSL gloss datasets on ACL Anthology or arXiv: my searches surfaced none, but coverage was limited to ~6 searches.
