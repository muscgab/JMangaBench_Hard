# JMangaBench_Hard v1.1 — a hard-text Japanese manga OCR benchmark

[English](README.md) | [中文](README_zh.md) · [Interactive leaderboard](https://muscgab.github.io/JMangaBench_Hard/) · Dataset (images): [Hugging Face](https://huggingface.co/datasets/muscgab/JMangaBench_Hard) · [ModelScope](https://www.modelscope.cn/datasets/muscgab/JMangaBench_Hard)

JMangaBench_Hard evaluates OCR models on the text that [JMangaBench_Read](https://github.com/muscgab/JMangaBench_Read) leaves out or rarely contains: sound effects drawn into the artwork, stylised and decorative lettering, titles, and handwriting. It is a companion to Read and uses the same page pool, normalization and model setups.

- 2,980 text boxes from 1,337 pages by 1,337 artists (one page per artist).
- All pages first posted between 2025-10-01 and 2026-10-01.
- Labels from three LLM readers with image tools and human review (850 boxes human-decided).
- A box is kept only if it has one accepted reading; boxes that two or more readings explain equally well are removed.
- v1.1 (2026-12-12): 37 labels corrected and 35 boxes removed after a re-check of 80 flagged boxes; all scores recomputed (see [Version history](#version-history)).

> **Note.** Every box here is a hard case. The scores show how models behave at the extreme end, not how well they read manga in everyday use. Most text on a typical page is ordinary dialogue and narration; for that, see [JMangaBench_Read](https://github.com/muscgab/JMangaBench_Read).

Found an error in a label, a score or the docs? Please [open an issue](https://github.com/muscgab/JMangaBench_Hard/issues). Corrections are welcome.

## Leaderboard

Ranked by score (mean 1 − normalized edit distance, defined in [Scoring](#scoring)). 2,980 boxes (v1.1); models run in fp16 unless stated in [Models](#models).

| # | Model | Arch | Params | Score ↑ | CER % ↓ | EM % ↑ | EM NFKC % ↑ |
|---|---|---|---|---|---|---|---|
| 1 | manga-ocr-charspot-v2-base † ◇ ◆ | CharDet | 47.2M | **97.50** | 2.77 | 92.92 | 92.48 |
| 2 | Hayai v2.7 Supernova auto | AR | 158M | **97.03** | 3.34 | 91.28 | 90.94 |
| 3 | manga-ocr-charspot-v2-small † ◇ ◆ | CharDet | 10.3M | **96.78** | 3.49 | 90.97 | 90.54 |
| 4 | manga-ocr-ar-experimental † ‡ | AR | 131M | **96.55** | 4.22 | 90.10 | 89.83 |
| 5 | manga-ocr-charspot-v2-tiny † ◇ ◆ | CharDet | 5.3M | **96.52** | 3.90 | 90.03 | 89.56 |
| 6 | manga-ocr-charspot-v2-nano † ◇ ◆ | CharDet | 1.9M | **95.10** | 5.63 | 86.34 | 85.47 |
| 7 | PaddleOCR-VL-1.6 manga LoRA v8_preview § | AR (VLM) | 906M | **94.72** | 6.03 | 86.21 | 70.47 |
| 8 | PaddleOCR-VL-1.6 manga LoRA v6 ※ | AR (VLM) | 959M | **92.37** | 8.75 | 79.90 | 70.57 |
| 9 | manga-ocr-base-CPT-flex † ¶ | AR | 111M | **90.59** | 10.76 | 75.64 | 75.34 |
| 10 | manga-ocr-nar-small † | NAR | 54M | **90.42** | 10.71 | 74.16 | 73.89 |
| 11 | manga-ocr-charspot-small † ◇ | CharDet | 11M | **90.30** | 11.01 | 75.17 | 74.60 |
| 12 | Hayai v2.5 Nova p256 | AR | 157M | **89.15** | 11.36 | 73.05 | 72.58 |
| 13 | Preview † | NAR | 196M | **89.12** | 12.38 | 71.81 | 70.37 |
| 14 | manga-ocr-nar-small-distil † | NAR | 30M | **87.83** | 13.80 | 69.87 | 69.56 |
| 15 | manga-ocr-charspot-nano † ◇ | CharDet | 1.7M | **85.32** | 17.49 | 65.97 | 65.44 |
| 16 | Hayai v2.1 | AR | 156M | **83.95** | 16.78 | 63.26 | 60.97 |
| 17 | baberuOCR v1.2 | AR | 113M | **82.06** | 20.44 | 63.93 | 61.41 |
| 18 | mangaOCR | AR | 111M | **55.78** | 48.16 | 31.41 | 29.83 |
| – | GPT-6.1 Sol * | LLM | — | 97.49 | 2.45 | 93.46 | 93.12 |
| – | Claude Opus 5.5 * | LLM | — | 94.19 | 5.77 | 85.50 | 84.90 |
| – | GPT-6.1 Terra * | LLM | — | 92.50 | 7.18 | 83.66 | 82.72 |

<details><summary>More models</summary>

| # | Model | Arch | Params | Score ↑ | CER % ↓ | EM % ↑ | EM NFKC % ↑ |
|---|---|---|---|---|---|---|---|
| – | ns3-98k † | AR | 131M | **97.38** | 3.09 | 92.42 | 92.15 |
| – | nar-small-R16 † △ | NAR | 54M | **94.43** | 6.74 | 84.33 | 84.06 |
| – | Hayai v2.5 Nova p384 | AR | 157M | **88.87** | 11.60 | 73.19 | 72.79 |
| – | Hayai v2.5 Nova p512 | AR | 157M | **88.64** | 11.84 | 72.35 | 71.95 |

**EM by subset**

| Model | agreed (2,130) | human (850) | sfx lettering (1,818) | handwritten (1,039) | box adjusted (75) |
|---|---|---|---|---|---|
| ns3-98k | 96.06 | 83.29 | 93.12 | 91.82 | 77.33 |
| nar-small-R16 | 91.31 | 66.82 | 84.71 | 84.70 | 62.67 |
| Hayai v2.5 Nova p384 | 82.35 | 50.24 | 69.80 | 78.44 | 50.67 |
| Hayai v2.5 Nova p512 | 82.21 | 47.65 | 69.42 | 76.61 | 44.00 |

</details>

- † Made by the authors of this benchmark (see [Conflict of interest](#conflict-of-interest)).
- ns3-98k is an experimental release by the authors, with the checkpoint selected on Hard. It is listed under "More models". It runs in FP16.
- ‡ manga-ocr-ar-experimental: an experimental release by the authors (ViT-B encoder, 2-layer autoregressive decoder). fp16 and fp32 outputs agree on 3,014 of 3,015 boxes.
- ¶ manga-ocr-base-CPT-flex: mangaOCR after continued pre-training by the authors; see the Read leaderboard notes.
- ◇ Character detection with a learned reading order and no text decoder.
- ◆ manga-ocr-charspot-v2 (base, small, tiny, nano; added 2026-12-26): the second series of the character-detection models ([package 2.2.0](https://github.com/muscgab/manga-ocr-charspot); weights: [base](https://huggingface.co/muscgab/manga-ocr-charspot-v2-base), [small](https://huggingface.co/muscgab/manga-ocr-charspot-v2-small), [tiny](https://huggingface.co/muscgab/manga-ocr-charspot-v2-tiny), [nano](https://huggingface.co/muscgab/manga-ocr-charspot-v2-nano)). Outputs come from each model's released `model.onnx` (fp32), one crop at a time, with the package's ONNX Runtime backend on a CPU. Read v1.2 (3,142 boxes) and a fixed subset of 500 boxes of this benchmark were used to stop training and pick the released checkpoints, so scores on those 500 boxes are slightly optimistic.
- △ nar-small-R16: an experimental model by the authors (branch `r16` of [muscgab/manga-ocr-nar-small](https://huggingface.co/muscgab/manga-ocr-nar-small/tree/r16)), listed without a rank.
- ※ PaddleOCR-VL-1.6 manga LoRA v6: [sorryhyun/paddleocr-vl-1.6-manga-lora](https://huggingface.co/sorryhyun/paddleocr-vl-1.6-manga-lora/tree/57e7c65024d753022299340b3b9b6aafc158a79b/v6), folder `v6` (commit 57e7c650), a fine-tune of [PaddlePaddle/PaddleOCR-VL-1.6](https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6); its training data include Manga109-s and COO. Added 2026-11-10: run on an Ascend 910B NPU in bf16 with the loading and generation code of its model card (batches of 16, greedy, at most 80 new tokens; no output reaches the limit). Crops are used as given, as for every model (its card suggests a 12% margin).
- § PaddleOCR-VL-1.6 manga LoRA v8_preview: [sorryhyun/paddleocr-vl-1.6-manga-lora](https://huggingface.co/sorryhyun/paddleocr-vl-1.6-manga-lora/tree/3ac66a6b855294f2916f23bda5b54b801bcebed7/v8_preview), folder `v8_preview` (commit 3ac66a6b), retrained with the same layout as v6 plus two added tokens (`♡`, `💢`). Added 2026-12-12: run in fp16 on an RTX 4070 with PyTorch 2.10 and Transformers 5.5.3, using the loading and generation code of its model card (prompt `OCR:`, greedy, at most 80 new tokens; no output reaches the limit). Crops are used as given, as for every model (its card suggests a margin of up to 4 px). In bf16: 94.70 / EM 86.04.
- \* LLM readers. The agreed reading of all three defines 2,130 of the labels, and their readings were shown during human review, so these rows are listed for reference and are not ranked. On the 850 human-decided boxes: GPT-6.1 Sol 91.21 / EM 77.06, Claude Opus 5.5 79.62 / EM 49.18, GPT-6.1 Terra 73.70 / EM 42.71.
- PaddleOCR-VL-For-Manga (on the Read leaderboard) was not measured for this version.
- Accuracy columns use batch-size-1 outputs (PaddleOCR-VL-1.6 manga LoRA v6: batches of 16, see ※). EM NFKC: exact match after Unicode NFKC only, for reference.

### EM by subset

| Model | agreed (2,130) | human (850) | sfx lettering (1,818) | handwritten (1,039) | box adjusted (75) |
|---|---|---|---|---|---|
| manga-ocr-charspot-v2-base | 95.59 | 86.24 | 94.17 | 91.72 | 84.00 |
| Hayai v2.7 Supernova auto | 95.63 | 80.35 | 92.35 | 90.18 | 73.33 |
| manga-ocr-charspot-v2-small | 94.27 | 82.71 | 92.68 | 89.03 | 78.67 |
| manga-ocr-ar-experimental | 95.40 | 76.82 | 91.09 | 89.32 | 73.33 |
| manga-ocr-charspot-v2-tiny | 93.71 | 80.82 | 92.02 | 87.97 | 78.67 |
| manga-ocr-charspot-v2-nano | 90.47 | 76.00 | 89.44 | 82.58 | 74.67 |
| PaddleOCR-VL-1.6 manga LoRA v8_preview | 91.74 | 72.35 | 87.51 | 84.99 | 72.00 |
| PaddleOCR-VL-1.6 manga LoRA v6 | 87.56 | 60.71 | 81.63 | 77.48 | 53.33 |
| manga-ocr-base-CPT-flex | 84.13 | 54.35 | 74.09 | 78.83 | 62.67 |
| manga-ocr-nar-small | 83.10 | 51.76 | 72.28 | 77.86 | 54.67 |
| manga-ocr-charspot-small | 83.24 | 54.94 | 73.49 | 79.11 | 50.67 |
| Hayai v2.5 Nova p256 | 82.02 | 50.59 | 70.02 | 77.96 | 49.33 |
| Preview | 81.08 | 48.59 | 70.19 | 75.26 | 52.00 |
| manga-ocr-nar-small-distil | 79.39 | 46.00 | 67.49 | 74.98 | 42.67 |
| manga-ocr-charspot-nano | 75.16 | 42.94 | 62.27 | 73.05 | 44.00 |
| Hayai v2.1 | 72.96 | 38.94 | 59.19 | 68.82 | 41.33 |
| baberuOCR v1.2 | 73.62 | 39.65 | 62.54 | 65.83 | 46.67 |
| mangaOCR | 38.83 | 12.82 | 23.21 | 43.50 | 18.67 |

### Accuracy

Click the chart to open the interactive version (subsets: all / agreed / human-decided / sfx lettering / handwritten / box adjusted). Use "More models" to show experimental models and additional configurations.

[![Score vs. parameter count](figures/accuracy_params.png)](https://muscgab.github.io/JMangaBench_Hard/)

### Why speed was removed

The speeds listed here mostly measured how much acceleration work had gone into each implementation, not the model itself: with the same weights on the same RTX 2080 Ti, the authors' first-series charspot base model (not listed here) takes 15.2 ms per crop with ONNX Runtime (fp32) and 3.7 ms with GPU kernels written for it (fp16; both figures are from its documentation and were timed on different crop sets). Most users run a model inside their own program and runtime, so these numbers do not predict the speed they will get. The benchmark and several of the listed models have the same authors, and those models had acceleration written for them, so the comparison was unfair to the others. Speed results and speed charts were removed on 2026-12-26; the last version with them is [commit 8625576](https://github.com/muscgab/JMangaBench_Hard/tree/8625576b42398835af01e2a7d2362b14efc16052).

## Data

### Source

Same page pool as JMangaBench_Read: black-and-white Japanese comic pages posted publicly online by independent artists, collected for research use. Source type and license follow [AnimeText](https://huggingface.co/datasets/deepghs/AnimeText).

| Rule | Value |
|---|---|
| Posting date | 2025-10-01 to 2026-10-01 |
| Artists | one page per artist, 1,337 artists |
| Color | black-and-white |
| Content rating | general 1,840 boxes, sensitive 374, questionable 129, explicit 637 |
| Language | Japanese |
| Excluded artists | those who publicly prohibit reposting or AI use |

The content rating is that of the source page. Some source pages contain adult content; the crops are tight text boxes, and the reviewer removed sensitive crops among the boxes seen in review.

### Relation to JMangaBench_Read

- No box is shared with Read v1.3.3 (main set or SFX set); boxes already in either set were removed from the candidates.
- 904 pages also have boxes in the Read main set (361 of them Read v1.2 pages, 543 v1.3 pages), and 176 pages have boxes in the Read SFX set. Different boxes on the same page are in different sets.

### Overlap with AnimeText

The lowest page ID in this benchmark is 10,055,261. The [AnimeText](https://huggingface.co/datasets/deepghs/AnimeText) image IDs range up to 8,475,567 and the [animetext-ocr](https://huggingface.co/datasets/JustANormalTinkerer/animetext-ocr) source image IDs up to 8,475,560, so no page is shared (dataset revisions of 2026-10-04).

### Box selection

The counts in the decision rules and human review below describe the construction of v1.0 (3,015 boxes); the other counts are for v1.1. See [Version history](#version-history).

**1. Detection.** The Read candidate pool: AnimeText YOLO12x detector, confidence ≥ 0.425, the smaller box kept for nested boxes; general pages keep all boxes, other pages up to 8 random boxes.

**2. Candidates.** Boxes of the pool that GPT-6.1 Sol had screened (Read step 2) and that are not in Read v1.3.3 or its SFX set. Kept: boxes Sol admitted or sent to review with usable quality. Removed: text cut off by the box, no text, prohibition notices, signatures, watermarks, promotion and non-Japanese text.

**3. Categories** (Sol's role and font labels; boxes in the final set):

| Category | Boxes |
|---|---|
| Sound effects, titles and artistic lettering | 2,359 |
| Very large sound effects and titles (excluded from Read as large decorative text) | 186 |
| Artistic or handwritten scene text (logos, signs, screens) | 113 |
| Handwritten dialogue | 256 |
| Other handwritten text (notes, narration, signs) | 66 |

### Labeling

**Readers.** Three LLMs read every candidate box independently, with the same instructions, the same output schema and the same four image tools: zoom into a region, rotate, enhance (contrast, invert, binarize, sharpen) and view the page around the box (only to judge box boundaries). Reasoning effort high. Besides the text, each reader reported alternative readings, whether the box is ambiguous (and why), whether it is unreadable, whether the crop is a usable single text box, the visual style and the orientation.

| Reader | Boxes read |
|---|---|
| GPT-6.1 Terra | 3,542 |
| GPT-6.1 Sol | 3,542 |
| Claude Opus 5.5 | 3,542 (3,115 through the API, 427 by Claude Code with the same instructions and tools) |

**Transcription rules** (given to the readers and applied in review):

- The characters inside the box in reading order; no spaces or line breaks; no correction from story context.
- Small and large kana, repeated characters, long-vowel marks and punctuation exactly as drawn.
- Symbols inside a text line are transcribed whatever their size (`♡`, `☆`, `♪`, `!?`, arrows). Floating decorations outside the text line are not. A box that contains only decorations is removed.
- Furigana are not transcribed. A voicing mark on a kana without a voiced form is written as the base character followed by `゛` (32 labels).
- `○` for circles, `〇` only as the kanji numeral zero.

**One accepted reading.** A box is removed when two or more different strings explain the image equally well, for example a vowel exclamation whose small or large kana cannot be told apart. Disagreement between readers alone is not a reason to remove a box; such boxes are decided by a human.

**Decision rules.**

| Case | Result | Boxes |
|---|---|---|
| Two or more readers flag the box as ambiguous or unreadable, majority reason "kana size" | removed | 125 |
| Two or more readers judge the crop unusable | removed | 87 |
| Three readings identical after normalization, no flag by Terra or Sol | agreed reading (Sol's spelling) | 2,161 |
| All other boxes | human review | 1,169 |
| — kept by the reviewer | human-decided label | 854 |
| — removed by the reviewer (no single accepted reading) | removed | 315 |

Of the 2,161 agreed boxes, 276 carry a flag by Opus alone.

**Human review.** One reviewer decided every box in the review queue in six sections:

| Section | Kept / reviewed |
|---|---|
| Three readings agree, some reader flagged the box | 78 / 99 |
| Two readings agree, some reader flagged the box | 304 / 412 |
| Three different readings, some reader flagged the box | 150 / 271 |
| Three different readings, no flag | 26 / 32 |
| Symbol rule check (whether a symbol is in the text line) | 63 / 80 |
| Two readings agree, no flag | 233 / 275 |

The interface showed the crop, the page around it and the three readings (plus Sol's earlier screening reading), never an OCR model's output. When two readings agreed, that reading was pre-filled. The reviewer could choose a reading, enter a new one, adjust the box or remove the box. Of the 854 kept labels, 99 equal all three readings, 498 two, 189 one and 68 none.

**Adjusted boxes.** In 75 kept boxes the detector box cut off part of the text or included unrelated text; the reviewer redrew the box and the crop was cut again from the page. `gt.jsonl` keeps both the final box (`xyxy`) and the detector box (`xyxy_yolo`).

**Repeated text.** Identical text drawn more than once on the same page is kept as separate boxes: 238 groups, 537 boxes.

### Subsets

| Subset | Definition | Boxes |
|---|---|---|
| all | all boxes | 2,980 |
| agreed | three identical readings, label not checked per box | 2,130 |
| human | human-decided label (v1.0 review and v1.1 re-check) | 850 |
| box adjusted | box redrawn in review | 75 |
| sfx lettering | majority visual style of the three readers | 1,818 |
| handwritten | 〃 | 1,039 |
| decorative font | 〃 | 73 |
| printed | 〃 | 50 |
| vertical / horizontal / curved or diagonal | majority orientation | 1,816 / 669 / 493 (2 mixed) |

Labels are short: median 3 characters, 560 boxes with 5 or more, longest 32.

### Development use

- No image from the page pool or the benchmark was used to train the authors' models. Whether the same pages also appear in other public manga collections used for training has not been checked. The private manga corpora used for charspot v2 were not de-duplicated page by page against this benchmark either, so a small overlap cannot be excluded for it.
- 19 boxes were in the authors' "Sol handwriting" development set (see the Read README), and 498 pages share other boxes with it.
- Aggregate statistics of the page pool informed the design of the authors' synthetic training data (see the Read README).
- During construction, the authors ran their models and others on a 2,693-box snapshot (2026-11-01) to check the labels. No model was trained, selected or tuned on it.
- charspot v2 (◆): a fixed subset of 500 boxes of this benchmark and the 3,142 boxes of Read v1.2 were used to decide when to stop training and which checkpoint to release.

## Scoring

Predictions and labels are normalized with **RIN v1.2**, the same rules as Read v1.3.3 ([Read: Scoring](https://github.com/muscgab/JMangaBench_Read#scoring)). Labels store the raw text (`text`) and the normalized text (`text_rin`).

**Metrics**

- Score (ranking metric): mean over all boxes of 1 − normalized edit distance (ICDAR 2019 ReCTS), × 100. Unlike Read, there is no printed / non-printed split: 98% of the boxes are not printed.

$$s_i = 1 - \frac{\mathrm{ED}(p_i, g_i)}{\max(|p_i|, |g_i|)}, \qquad \text{Score} = \frac{100}{N}\sum_i s_i$$

- CER: total edit distance / total label characters.
- EM: fraction of boxes with an exact match.

## Models

| Model | Weights | Settings |
|---|---|---|
| manga-ocr-ar-experimental † | [muscgab/manga-ocr-ar-experimental](https://huggingface.co/muscgab/manga-ocr-ar-experimental), tag `ema106k` | fp16; the inference code released with the model (CUDA graph for the decoder step) |
| ns3-98k † | [ns3-98k](https://huggingface.co/muscgab/manga-ocr-ar-experimental/tree/ns3-98k) | FP16, CUDA graphs for encoding and decoding |
| Hayai v2.7 Supernova auto | [Supernova](https://huggingface.co/JustANormalTinkerer/hayai-ocr-v2.7-supernova/tree/d57661b3e03e3b60f2814a1c039b31e06091f8b0) | model card default `max_patches="auto"`, the model's own generation code, FP16 CUDA Graph; weights as published on 2026-12-26 |
| manga-ocr-base-CPT-flex † | [muscgab/manga-ocr-base-CPT-flex](https://huggingface.co/muscgab/manga-ocr-base-CPT-flex) | encoder fp16, decoder fp32; the CUDA path of the released package |
| manga-ocr-nar-small † | [muscgab/manga-ocr-nar-small](https://huggingface.co/muscgab/manga-ocr-nar-small) | fp16; the CUDA backend released with the model |
| manga-ocr-nar-small-distil † | [muscgab/manga-ocr-nar-small-distil](https://huggingface.co/muscgab/manga-ocr-nar-small-distil) | fp16 with simulated int8; the CUDA backend released with the model |
| manga-ocr-charspot-small † | [muscgab/manga-ocr-charspot-small](https://huggingface.co/muscgab/manga-ocr-charspot-small) | fp32; the CUDA backend released with the model |
| manga-ocr-charspot-nano † | [muscgab/manga-ocr-charspot-nano](https://huggingface.co/muscgab/manga-ocr-charspot-nano) | dense network fp16; the CUDA backend released with the model |
| manga-ocr-charspot-v2-base † ◆ | [muscgab/manga-ocr-charspot-v2-base](https://huggingface.co/muscgab/manga-ocr-charspot-v2-base) | fp32; `model.onnx` of package 2.2.0, ONNX Runtime on a CPU; one crop at a time |
| manga-ocr-charspot-v2-small † ◆ | [muscgab/manga-ocr-charspot-v2-small](https://huggingface.co/muscgab/manga-ocr-charspot-v2-small) | fp32; `model.onnx` of package 2.2.0, ONNX Runtime on a CPU; one crop at a time |
| manga-ocr-charspot-v2-tiny † ◆ | [muscgab/manga-ocr-charspot-v2-tiny](https://huggingface.co/muscgab/manga-ocr-charspot-v2-tiny) | fp32; `model.onnx` of package 2.2.0, ONNX Runtime on a CPU; one crop at a time |
| manga-ocr-charspot-v2-nano † ◆ | [muscgab/manga-ocr-charspot-v2-nano](https://huggingface.co/muscgab/manga-ocr-charspot-v2-nano) | fp32; `model.onnx` of package 2.2.0, ONNX Runtime on a CPU; one crop at a time |
| nar-small-R16 † | [muscgab/manga-ocr-nar-small, branch `r16`](https://huggingface.co/muscgab/manga-ocr-nar-small/tree/r16) | fp16; the CUDA backend on that branch |
| Preview † | [muscgab/manga-ocr-nar-preview](https://huggingface.co/muscgab/manga-ocr-nar-preview) | fp16 |
| Hayai v2.1 | [JustANormalTinkerer/hayai-ocr-v2](https://huggingface.co/JustANormalTinkerer/hayai-ocr-v2) (main branch = v2.1) | 256 patches; greedy; fp16 |
| Hayai v2.5 Nova | [JustANormalTinkerer/hayai-ocr-v2.5-nova](https://huggingface.co/JustANormalTinkerer/hayai-ocr-v2.5-nova) | 256 / 384 / 512 patches; otherwise as above |
| baberuOCR v1.2 | [genshiai-daichi/baberu-ocr](https://huggingface.co/genshiai-daichi/baberu-ocr), tag `v1.2` | fp16; README generation settings, except at most 128 new tokens |
| PaddleOCR-VL-1.6 manga LoRA v8_preview § | [sorryhyun/paddleocr-vl-1.6-manga-lora](https://huggingface.co/sorryhyun/paddleocr-vl-1.6-manga-lora/tree/3ac66a6b855294f2916f23bda5b54b801bcebed7/v8_preview), folder `v8_preview`, commit `3ac66a6b` | fp16 (merged in bf16, then cast); the model card's code: PEFT merge of the LoRA, then `lm.safetensors`, then the `♡` / `💢` rows of `vocab.safetensors`; prompt `OCR:`; greedy; at most 80 new tokens; left padding |
| PaddleOCR-VL-1.6 manga LoRA v6 ※ | [sorryhyun/paddleocr-vl-1.6-manga-lora](https://huggingface.co/sorryhyun/paddleocr-vl-1.6-manga-lora/tree/57e7c65024d753022299340b3b9b6aafc158a79b/v6), folder `v6`, commit `57e7c650` | bf16 on an Ascend 910B; the model card's code: PEFT merge of the LoRA, then `lm.safetensors`; prompt `OCR:`; greedy; at most 80 new tokens; batches of 16 sorted by crop area, left padding |
| mangaOCR | [kha-white/manga-ocr-base](https://huggingface.co/kha-white/manga-ocr-base) | fp16; package defaults otherwise |

## Conflict of interest

manga-ocr-ar-experimental, manga-ocr-nar-small, nar-small-R16, manga-ocr-nar-small-distil, manga-ocr-charspot-small, manga-ocr-charspot-nano, manga-ocr-charspot-v2-base, -small, -tiny and -nano, manga-ocr-base-CPT-flex and Preview are made by the authors of this benchmark.

- Labels come from three third-party LLMs and human review. The v1.0 review interface showed LLM readings only, no OCR model outputs. The v1.1 re-check showed one OCR model's reading and suggested corrections from the flag list (see [Version history](#version-history)).
- Box selection and the v1.0 labels do not use any OCR model output. The 80 boxes re-checked for v1.1 were chosen by where one OCR model's reading differed from the label.
- All model predictions and the scoring script are released.

## Limitations

- The 2,130 agreed labels are not checked per box, and no random audit of them has been done.
- One person reviewed all 1,169 boxes of the v1.0 review queue and the 80 boxes of the v1.1 re-check. When two readings agreed, that reading was pre-filled.
- The removal rule ("one accepted reading") was applied by LLM flags and by one reviewer; another reviewer may draw the line elsewhere, especially for small kana and repeated marks.
- The LLM readings were shown in review, so the LLM rows are biased upward even on the human-decided boxes.
- The candidates come from GPT-6.1 Sol's screening; boxes it judged unreadable or damaged are not included.
- All boxes were cropped by one detector (AnimeText YOLO12x), except 75 boxes redrawn by hand.
- Labels are short (median 3 characters), so EM moves in large steps per box and a few characters decide a score.
- One source type (recent fan and original works).

## Usage

```bash
pip install regex
python eval/score.py --pred my_preds.jsonl --name my_model --out results/my_model.json
```

`my_preds.jsonl`: one line per box, `{"key": "10055261_6", "pred": "グイッ"}`. Missing keys count as empty predictions.

| Location | Content |
|---|---|
| `data/gt.jsonl` | labels and metadata, 2,980 boxes (v1.1) |
| `data/changes_v1.1.jsonl` | the 80 boxes re-checked for v1.1: action (`relabel` / `remove` / `keep`), old and new label |
| `data/llm_readings.jsonl` | three LLM readings per box |
| `data/predictions/` | outputs of all listed models (batch size 1; PaddleOCR-VL-1.6 manga LoRA v6: batches of 16). `lat_ms` fields are left from the archived speed tests |
| `eval/` | scoring script and RIN normalization code |
| `speed/` | speed-test scripts (archive, no longer updated) |
| `results/` | raw speed results per model (archive, no longer updated) |
| `figures/`, `docs/` | chart scripts, static charts and the interactive leaderboard |
| [Hugging Face](https://huggingface.co/datasets/muscgab/JMangaBench_Hard) / [ModelScope](https://www.modelscope.cn/datasets/muscgab/JMangaBench_Hard) | crop images at original resolution: `crops/<key>.png`, with `crops/metadata.jsonl` (both v1.1; Hugging Face has all 2,980 crops, ModelScope 2,950, because its content review removed 30) |

`gt.jsonl` fields: `key`, `file`, `text`, `text_rin`, `n_chars`, `review` (`consensus` / `human`), `box_edited`, `xyxy`, `xyxy_yolo`, `crop_wh`, `page_id`, `box`, `rating`, `visual_style`, `orientation`, `sol_role`, `sol_font`, `review_sec`.

For evaluation only. Do not use for training.

## Version history

**2026-12-26 (v1.1, Hayai v2.7).** Hayai v2.7 Supernova re-run with the weights now published ([`d57661b`](https://huggingface.co/JustANormalTinkerer/hayai-ocr-v2.7-supernova/tree/d57661b3e03e3b60f2814a1c039b31e06091f8b0)) and the model card's default `max_patches="auto"`: score 96.76 → 97.03, CER 4.14 → 3.34, EM 90.70 → 91.28. The previous row used the weights of [`517bdee`](https://huggingface.co/JustANormalTinkerer/hayai-ocr-v2.7-supernova/tree/517bdeeb64b68c08939e12f7211e99943c1e1640) with 256 patches; its predictions stay in `data/predictions/`.

**2026-12-26 (v1.1, models).** manga-ocr-charspot-v2-base, -small, -tiny and -nano added (accuracy only; `model.onnx`, fp32, on a CPU). Speed columns, the speed section and the speed charts removed from the README and web page (reason above); the chart now plots the score against parameter count. `speed/` and `results/` are kept as an archive. No box, label or scoring change.

**v1.1 (2026-12-12).** An outside list flagged 80 boxes whose label differed from an OCR model's reading; the readings in the list are identical to those of Hayai v2.7 Supernova p256 on 69 of the 80 boxes. The reviewer decided each of the 80 boxes from the crop; the review page also showed the list's OCR reading and its suggested correction (65 boxes had one), pre-filled as the new label. Result: 37 labels corrected (36 equal the suggestion), 35 boxes removed and 8 labels kept. The 45 kept boxes count as human-decided from v1.1 on (11 of them were agreed boxes). The set goes from 3,015 to 2,980 boxes (agreed 2,130, human 850) on 1,337 pages. Every score was recomputed on v1.1 from the same model outputs; no model was rerun, and the speed results are those measured on the 3,015 v1.0 crops.

- Only boxes flagged from one model's readings were re-checked. The corrections therefore help that model and models that read like it most; a wrong label that this model reads the same way would not have been flagged.
- `data/changes_v1.1.jsonl` lists the 80 boxes with the old and new labels.
- Hugging Face holds v1.1 (2,980 crops, v1.1 metadata). ModelScope was updated to v1.1 on 2026-12-26 (v1.1 metadata, the 35 removed crops deleted); its content review had removed 30 of the remaining 2,980 crops, so use Hugging Face for full-benchmark scores.
- v1.0 labels and scores: commit `e6c1d4e`.

## Corrections

If you find any error (a wrong label, a box that should not be in the set, a scoring problem), please [open an issue](https://github.com/muscgab/JMangaBench_Hard/issues). Fixes go into the next version.

## License

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) for data and code.

## Citation

```bibtex
@misc{jmangabench_hard,
  title  = {JMangaBench\_Hard: Sound Effects, Stylised Lettering and Handwriting in Japanese Manga OCR},
  year   = {2026},
  url    = {https://github.com/muscgab/JMangaBench_Hard}
}
```
