# JMangaBench_Hard v1.2 — a hard-text Japanese manga OCR benchmark

[English](README.md) | [中文](README_zh.md) · [Interactive leaderboard](https://muscgab.github.io/JMangaBench_Hard/) · Dataset (images): [Hugging Face](https://huggingface.co/datasets/muscgab/JMangaBench_Hard) · [ModelScope](https://www.modelscope.cn/datasets/muscgab/JMangaBench_Hard)

JMangaBench_Hard evaluates OCR models on the text that [JMangaBench_Read](https://github.com/muscgab/JMangaBench_Read) leaves out or rarely contains: sound effects drawn into the artwork, stylised and decorative lettering, titles, and handwriting. It is a companion to Read and uses the same page pool, normalization and model setups.

- 2,939 text boxes from 1,327 pages by 1,327 artists (one page per artist).
- All pages first posted between 2025-10-01 and 2026-10-01.
- Labels from three LLM readers with image tools and human review (835 boxes human-decided).
- A box is kept only if it has one accepted reading; boxes that two or more readings explain equally well are removed.
- v1.2 (2026-12-26): 7 labels corrected and 41 boxes removed after a human decided 113 flagged boxes; all scores recomputed. v1.1 (2026-12-12): 37 labels corrected, 35 boxes removed. See [Version history](#version-history).

> **Note.** Every box here is a hard case. The scores show how models behave at the extreme end, not how well they read manga in everyday use. Most text on a typical page is ordinary dialogue and narration; for that, see [JMangaBench_Read](https://github.com/muscgab/JMangaBench_Read).

Found an error in a label, a score or the docs? Please [open an issue](https://github.com/muscgab/JMangaBench_Hard/issues). Corrections are welcome.

## Leaderboard

Ranked by score (mean 1 − normalized edit distance, defined in [Scoring](#scoring)). 2,939 boxes (v1.2); models run in fp16 unless stated in [Models](#models).

| # | Model | Arch | Params | Score ↑ | CER % ↓ | EM % ↑ | EM NFKC % ↑ |
|---|---|---|---|---|---|---|---|
| 1 | manga-ocr-charspot-v2-base † ◇ ◆ | CharDet | 47.2M | **97.88** | 2.42 | 93.77 | 93.37 |
| 2 | Hayai v2.7 Supernova auto | AR | 158M | **97.33** | 3.10 | 91.90 | 91.60 |
| 3 | manga-ocr-charspot-v2-small † ◇ ◆ | CharDet | 10.3M | **97.20** | 3.13 | 91.83 | 91.43 |
| 4 | manga-ocr-ar-experimental † ‡ | AR | 131M | **96.91** | 3.91 | 90.88 | 90.64 |
| 5 | manga-ocr-charspot-v2-tiny † ◇ ◆ | CharDet | 5.3M | **96.91** | 3.55 | 90.81 | 90.37 |
| 6 | manga-ocr-charspot-v2-nano † ◇ ◆ | CharDet | 1.9M | **95.48** | 5.28 | 87.14 | 86.29 |
| 7 | PaddleOCR-VL-1.6 manga LoRA v8_preview § | AR (VLM) | 906M | **95.01** | 5.76 | 86.83 | 71.01 |
| 8 | PaddleOCR-VL-1.6 manga LoRA v6 ※ | AR (VLM) | 959M | **92.61** | 8.56 | 80.40 | 71.08 |
| 9 | manga-ocr-base-CPT-flex † ¶ | AR | 111M | **91.05** | 10.39 | 76.45 | 76.18 |
| 10 | manga-ocr-nar-small † | NAR | 54M | **90.81** | 10.40 | 74.92 | 74.69 |
| 11 | manga-ocr-charspot-small † ◇ | CharDet | 11M | **90.63** | 10.68 | 75.77 | 75.23 |
| 12 | Preview † | NAR | 196M | **89.57** | 12.02 | 72.58 | 71.11 |
| 13 | Hayai v2.5 Nova p256 | AR | 157M | **89.45** | 11.13 | 73.63 | 73.15 |
| 14 | manga-ocr-nar-small-distil † | NAR | 30M | **88.19** | 13.49 | 70.53 | 70.26 |
| 15 | manga-ocr-charspot-nano † ◇ | CharDet | 1.7M | **85.65** | 17.16 | 66.52 | 66.01 |
| 16 | Hayai v2.1 | AR | 156M | **84.34** | 16.49 | 63.80 | 61.52 |
| 17 | baberuOCR v1.2 | AR | 113M | **82.33** | 20.23 | 64.44 | 61.96 |
| 18 | mangaOCR | AR | 111M | **56.01** | 47.96 | 31.71 | 30.11 |
| – | GPT-6.1 Sol * | LLM | — | 97.54 | 2.42 | 93.57 | 93.26 |
| – | Claude Opus 5.5 * | LLM | — | 94.20 | 5.75 | 85.64 | 85.03 |
| – | GPT-6.1 Terra * | LLM | — | 92.44 | 7.24 | 83.50 | 82.61 |

<details><summary>More models</summary>

| # | Model | Arch | Params | Score ↑ | CER % ↓ | EM % ↑ | EM NFKC % ↑ |
|---|---|---|---|---|---|---|---|
| – | ns3-98k † | AR | 131M | **97.72** | 2.78 | 93.16 | 92.92 |
| – | nar-small-R16 † △ | NAR | 54M | **94.85** | 6.38 | 85.20 | 84.96 |
| – | Hayai v2.5 Nova p384 | AR | 157M | **89.18** | 11.34 | 73.87 | 73.46 |
| – | Hayai v2.5 Nova p512 | AR | 157M | **88.94** | 11.59 | 73.02 | 72.61 |

**EM by subset**

| Model | agreed (2,104) | human (835) | sfx lettering (1,802) | handwritten (1,019) | box adjusted (72) |
|---|---|---|---|---|---|
| ns3-98k | 96.91 | 83.71 | 93.62 | 92.74 | 77.78 |
| nar-small-R16 | 92.11 | 67.78 | 85.46 | 85.57 | 65.28 |
| Hayai v2.5 Nova p384 | 82.98 | 50.90 | 70.31 | 79.49 | 52.78 |
| Hayai v2.5 Nova p512 | 82.84 | 48.26 | 69.92 | 77.72 | 45.83 |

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
- \* LLM readers. The agreed reading of all three defines 2,104 of the labels, and their readings were shown during human review, so these rows are listed for reference and are not ranked. On the 835 human-decided boxes: GPT-6.1 Sol 91.33 / EM 77.37, Claude Opus 5.5 79.58 / EM 49.46, GPT-6.1 Terra 73.40 / EM 41.92.
- PaddleOCR-VL-For-Manga (on the Read leaderboard) was not measured for this version.
- Accuracy columns use batch-size-1 outputs (PaddleOCR-VL-1.6 manga LoRA v6: batches of 16, see ※). EM NFKC: exact match after Unicode NFKC only, for reference.

### EM by subset

| Model | agreed (2,104) | human (835) | sfx lettering (1,802) | handwritten (1,019) | box adjusted (72) |
|---|---|---|---|---|---|
| manga-ocr-charspot-v2-base | 96.44 | 87.07 | 94.67 | 92.93 | 84.72 |
| Hayai v2.7 Supernova auto | 96.15 | 81.20 | 92.90 | 90.97 | 75.00 |
| manga-ocr-charspot-v2-small | 95.10 | 83.59 | 93.29 | 90.09 | 79.17 |
| manga-ocr-ar-experimental | 96.20 | 77.49 | 91.68 | 90.19 | 75.00 |
| manga-ocr-charspot-v2-tiny | 94.49 | 81.56 | 92.67 | 88.71 | 81.94 |
| manga-ocr-charspot-v2-nano | 91.21 | 76.89 | 90.01 | 83.51 | 77.78 |
| PaddleOCR-VL-1.6 manga LoRA v8_preview | 92.35 | 72.93 | 88.12 | 85.77 | 73.61 |
| PaddleOCR-VL-1.6 manga LoRA v6 | 88.17 | 60.84 | 82.13 | 77.92 | 54.17 |
| manga-ocr-base-CPT-flex | 85.03 | 54.85 | 74.75 | 79.78 | 62.50 |
| manga-ocr-nar-small | 83.89 | 52.34 | 72.92 | 78.70 | 56.94 |
| manga-ocr-charspot-small | 84.08 | 54.85 | 73.92 | 79.88 | 51.39 |
| Preview | 81.80 | 49.34 | 70.81 | 76.15 | 54.17 |
| Hayai v2.5 Nova p256 | 82.56 | 51.14 | 70.53 | 78.70 | 51.39 |
| manga-ocr-nar-small-distil | 80.18 | 46.23 | 67.92 | 75.96 | 44.44 |
| manga-ocr-charspot-nano | 75.81 | 43.11 | 62.60 | 73.90 | 44.44 |
| Hayai v2.1 | 73.57 | 39.16 | 59.60 | 69.68 | 41.67 |
| baberuOCR v1.2 | 74.10 | 40.12 | 62.99 | 66.54 | 48.61 |
| mangaOCR | 39.26 | 12.69 | 23.42 | 43.96 | 19.44 |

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
| Artists | one page per artist, 1,327 artists |
| Color | black-and-white |
| Content rating | general 1,813 boxes, sensitive 371, questionable 127, explicit 628 |
| Language | Japanese |
| Excluded artists | those who publicly prohibit reposting or AI use |

The content rating is that of the source page. Some source pages contain adult content; the crops are tight text boxes, and the reviewer removed sensitive crops among the boxes seen in review.

### Relation to JMangaBench_Read

- No box is shared with Read v1.3.3 (main set or SFX set); boxes already in either set were removed from the candidates.
- 900 pages also have boxes in the Read main set (v1.3.4; 359 of them Read v1.2 pages, 541 v1.3 pages), and 176 pages have boxes in the Read SFX set. Different boxes on the same page are in different sets.

### Overlap with AnimeText

The lowest page ID in this benchmark is 10,055,261. The [AnimeText](https://huggingface.co/datasets/deepghs/AnimeText) image IDs range up to 8,475,567 and the [animetext-ocr](https://huggingface.co/datasets/JustANormalTinkerer/animetext-ocr) source image IDs up to 8,475,560, so no page is shared (dataset revisions of 2026-10-04).

### Box selection

The counts in the decision rules and human review below describe the construction of v1.0 (3,015 boxes); the other counts are for v1.2. See [Version history](#version-history).

**1. Detection.** The Read candidate pool: AnimeText YOLO12x detector, confidence ≥ 0.425, the smaller box kept for nested boxes; general pages keep all boxes, other pages up to 8 random boxes.

**2. Candidates.** Boxes of the pool that GPT-6.1 Sol had screened (Read step 2) and that are not in Read v1.3.3 or its SFX set. Kept: boxes Sol admitted or sent to review with usable quality. Removed: text cut off by the box, no text, prohibition notices, signatures, watermarks, promotion and non-Japanese text.

**3. Categories** (Sol's role and font labels; boxes in the final set):

| Category | Boxes |
|---|---|
| Sound effects, titles and artistic lettering | 2,329 |
| Very large sound effects and titles (excluded from Read as large decorative text) | 185 |
| Artistic or handwritten scene text (logos, signs, screens) | 112 |
| Handwritten dialogue | 248 |
| Other handwritten text (notes, narration, signs) | 65 |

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
- Furigana are not transcribed. A voicing mark on a kana without a voiced form is written as the base character followed by `゛` (30 labels).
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

**Adjusted boxes.** In 75 boxes kept in v1.0 (72 left in v1.2) the detector box cut off part of the text or included unrelated text; the reviewer redrew the box and the crop was cut again from the page. `gt.jsonl` keeps both the final box (`xyxy`) and the detector box (`xyxy_yolo`).

**Repeated text.** Identical text drawn more than once on the same page is kept as separate boxes: 235 groups, 530 boxes.

### Subsets

| Subset | Definition | Boxes |
|---|---|---|
| all | all boxes | 2,939 |
| agreed | three identical readings, label not checked per box | 2,104 |
| human | human-decided label (v1.0 review, v1.1 and v1.2 re-checks) | 835 |
| box adjusted | box redrawn in review | 72 |
| sfx lettering | majority visual style of the three readers | 1,802 |
| handwritten | 〃 | 1,019 |
| decorative font | 〃 | 73 |
| printed | 〃 | 50 |
| vertical / horizontal / curved or diagonal | majority orientation | 1,786 / 664 / 487 (2 mixed) |

Labels are short: median 3 characters, 552 boxes with 5 or more, longest 32.

### Development use

- No image from the page pool or the benchmark was used to train the authors' models. Whether the same pages also appear in other public manga collections used for training has not been checked. The private manga corpora used for charspot v2 were not de-duplicated page by page against this benchmark either, so a small overlap cannot be excluded for it.
- 19 boxes were in the authors' "Sol handwriting" development set (see the Read README), and 493 pages share other boxes with it.
- Aggregate statistics of the page pool informed the design of the authors' synthetic training data (see the Read README).
- During construction, the authors ran their models and others on a 2,693-box snapshot (2026-11-01) to check the labels. No model was trained, selected or tuned on it.
- charspot v2 (◆): a fixed subset of 500 boxes of this benchmark and the 3,142 boxes of Read v1.2 were used to decide when to stop training and which checkpoint to release.

## Scoring

Predictions and labels are normalized with **RIN v1.2**, the same rules as Read v1.3.4 ([Read: Scoring](https://github.com/muscgab/JMangaBench_Read#scoring)). Labels store the raw text (`text`) and the normalized text (`text_rin`).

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

- Labels come from three third-party LLMs and human review. The v1.0 review interface showed LLM readings only, no OCR model outputs. The v1.1 re-check showed one OCR model's reading and suggested corrections from the flag list. In the v1.2 re-check, readings of two OCR models, one of them the authors', were available in a folded panel (see [Version history](#version-history)).
- Box selection and the v1.0 labels do not use any OCR model output. The 80 boxes re-checked for v1.1 were chosen by where one OCR model's reading differed from the label. The boxes re-checked for v1.2 were partly picked by where OCR models, including the authors', differ from the label.
- All model predictions and the scoring script are released.

## Limitations

- The 2,104 agreed labels are not checked per box by a human. The only random check is by a model: in v1.2, Gemini 4 Neon read 100 random boxes and flagged none.
- One person reviewed all 1,169 boxes of the v1.0 review queue the 80 boxes of the v1.1 re-check and the 113 boxes of the v1.2 re-check. When two readings agreed, that reading was pre-filled.
- The removal rule ("one accepted reading") was applied by LLM flags and by one reviewer; another reviewer may draw the line elsewhere, especially for small kana and repeated marks.
- The LLM readings were shown in review, so the LLM rows are biased upward even on the human-decided boxes.
- The candidates come from GPT-6.1 Sol's screening; boxes it judged unreadable or damaged are not included.
- All boxes were cropped by one detector (AnimeText YOLO12x), except 72 boxes redrawn by hand.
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
| `data/gt.jsonl` | labels and metadata, 2,939 boxes (v1.2) |
| `data/changes_v1.2.jsonl` | the 113 boxes decided for v1.2, same fields as below |
| `data/changes_v1.1.jsonl` | the 80 boxes re-checked for v1.1: action (`relabel` / `remove` / `keep`), old and new label |
| `data/llm_readings.jsonl` | three LLM readings per box |
| `data/predictions/` | outputs of all listed models (batch size 1; PaddleOCR-VL-1.6 manga LoRA v6: batches of 16). `lat_ms` fields are left from the archived speed tests |
| `eval/` | scoring script and RIN normalization code |
| `speed/` | speed-test scripts (archive, no longer updated) |
| `results/` | raw speed results per model (archive, no longer updated) |
| `figures/`, `docs/` | chart scripts, static charts and the interactive leaderboard |
| [Hugging Face](https://huggingface.co/datasets/muscgab/JMangaBench_Hard) / [ModelScope](https://www.modelscope.cn/datasets/muscgab/JMangaBench_Hard) | crop images at original resolution: `crops/<key>.png`, with `crops/metadata.jsonl` (both v1.2; Hugging Face has all 2,939 crops, ModelScope 2,910, because its content review removed 29) |

`gt.jsonl` fields: `key`, `file`, `text`, `text_rin`, `n_chars`, `review` (`consensus` / `human`), `box_edited`, `xyxy`, `xyxy_yolo`, `crop_wh`, `page_id`, `box`, `rating`, `visual_style`, `orientation`, `sol_role`, `sol_font`, `review_sec`.

For evaluation only. Do not use for training.

## Version history

**v1.2 (2026-12-26).** The labels were checked again, and a human decided 113 boxes: 7 labels corrected, 41 boxes removed, 65 kept. The set goes from 2,980 to 2,939 boxes (agreed 2,104, human 835) on 1,327 pages. The 72 boxes corrected or kept count as human-decided from v1.2 on (5 of them were agreed boxes). RIN and all predictions are unchanged; every score was recomputed.

- Checked: 512 boxes picked by rules, and 100 drawn at random from the rest. The rules pick a box when two or more of five OCR models share a reading that differs from the label, when none of the three strongest agrees with the label, when one of those three differs from it only in kana size or punctuation, or when two of the LLM readers differ only in that. The five models: Hayai v2.7 Supernova, PaddleOCR-VL-1.6 manga LoRA v8_preview and a development checkpoint of charspot v2 base (the three strongest), mangaOCR and baberuOCR. The 80 boxes of the v1.1 re-check were left out.
- Gemini 4 Neon read each crop before it saw the label, then proposed to keep, correct or remove the box. It flagged none of the 100 random boxes. Claude Opus 5.6 read the flagged boxes again, plus 87 unflagged ones where Gemini's own first reading, or a reading shared by manga-ocr-charspot-v2-base and Hayai v2.7, differs from the label. Eight more boxes with Chinese text were added to the list.
- The review page showed the crop, the page around it, the current label and a suggested decision as the default; the readings of Gemini, manga-ocr-charspot-v2-base and Hayai v2.7 were in a folded panel. The reviewer followed the suggestion in 70 of the 113. Boxes were removed when more than one reading fits, when the crop is not usable, or when the text is Chinese (14 boxes).
- EM rises by 0.30–0.87 points per OCR model, and Preview moves ahead of Hayai v2.5 Nova p256. The models have not changed; for every OCR model most of the rise comes from the removed boxes: 27 of the 41 had counted as errors for manga-ocr-charspot-v2-base, 18 for Hayai v2.7 and 37 for mangaOCR. The flags came partly from OCR models, including the authors', so the changes favor models that read like them.
- The check misses errors. As a test, Gemini also read 72 boxes of the v1.1 re-check with their v1.0 labels: it flagged 24 of the 37 labels that v1.1 had corrected and 17 of the 35 boxes that v1.1 had removed.
- `data/changes_v1.2.jsonl` lists the 113 boxes with the old and new labels. v1.1 labels and scores: commit `d579f50`.

**2026-12-26 (v1.1, Hayai v2.7).** Hayai v2.7 Supernova re-run with the weights now published ([`d57661b`](https://huggingface.co/JustANormalTinkerer/hayai-ocr-v2.7-supernova/tree/d57661b3e03e3b60f2814a1c039b31e06091f8b0)) and the model card's default `max_patches="auto"`: score 96.76 → 97.03, CER 4.14 → 3.34, EM 90.70 → 91.28. The previous row used the weights of [`517bdee`](https://huggingface.co/JustANormalTinkerer/hayai-ocr-v2.7-supernova/tree/517bdeeb64b68c08939e12f7211e99943c1e1640) with 256 patches; its predictions stay in `data/predictions/`.

**2026-12-26 (v1.1, models).** manga-ocr-charspot-v2-base, -small, -tiny and -nano added (accuracy only; `model.onnx`, fp32, on a CPU). Speed columns, the speed section and the speed charts removed from the README and web page (reason above); the chart now plots the score against parameter count. `speed/` and `results/` are kept as an archive. No box, label or scoring change.

**v1.1 (2026-12-12).** An outside list flagged 80 boxes whose label differed from an OCR model's reading; the readings in the list are identical to those of Hayai v2.7 Supernova p256 on 69 of the 80 boxes. The reviewer decided each of the 80 boxes from the crop; the review page also showed the list's OCR reading and its suggested correction (65 boxes had one), pre-filled as the new label. Result: 37 labels corrected (36 equal the suggestion), 35 boxes removed and 8 labels kept. The 45 kept boxes count as human-decided from v1.1 on (11 of them were agreed boxes). The set goes from 3,015 to 2,980 boxes (agreed 2,130, human 850) on 1,337 pages. Every score was recomputed on v1.1 from the same model outputs; no model was rerun, and the speed results are those measured on the 3,015 v1.0 crops.

- Only boxes flagged from one model's readings were re-checked. The corrections therefore help that model and models that read like it most; a wrong label that this model reads the same way would not have been flagged.
- `data/changes_v1.1.jsonl` lists the 80 boxes with the old and new labels.
- Hugging Face and ModelScope now hold v1.2. The content review of ModelScope removed 29 of the 2,939 crops, so use Hugging Face for full-benchmark scores.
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
