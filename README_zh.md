# JMangaBench_Hard v1.2：日文漫画难文字 OCR 评测集

[English](README.md) | [中文](README_zh.md) · [交互式榜单](https://muscgab.github.io/JMangaBench_Hard/) · 数据集（图片）：[Hugging Face](https://huggingface.co/datasets/muscgab/JMangaBench_Hard) · [ModelScope](https://www.modelscope.cn/datasets/muscgab/JMangaBench_Hard)

JMangaBench_Hard 评测 OCR 模型在 [JMangaBench_Read](https://github.com/muscgab/JMangaBench_Read) 不收录或很少出现的文字上的表现：画进画面里的拟声词、风格化与装饰字体、标题和手写字。它是 Read 的姊妹集，页面池、归一化规则和参评模型设置都与 Read 相同。

- 2,939 个文字框，来自 1,327 页、1,327 位画师（每位画师一页）。
- 全部页面首次发布于 2025-10-01 至 2026-10-01。
- 标签来自三个带图像工具的 LLM 识别器和人工审核，其中 835 框由人工裁定。
- 只收有唯一公认读法的框；两种及以上读法都能同样解释图像的框一律删除。
- v1.2（2026-12-26）：人工决定 113 个被标记的框，改正 7 个标签、删除 41 个框，全部成绩重算。v1.1（2026-12-12）：改正 37 个标签、删除 35 个框。见[版本记录](#版本记录)。

> **说明：** 本集只收难例。分数反映的是模型在极端情况下的表现，不代表日常读漫画时的真实水平。一般页面上的文字以普通对白和旁白为主，这部分请看 [JMangaBench_Read](https://github.com/muscgab/JMangaBench_Read)。

发现标签、分数或文档有错误，欢迎[提 issue](https://github.com/muscgab/JMangaBench_Hard/issues) 联系我们。

## 排行榜

按得分排名（1 − 归一化编辑距离的平均值，定义见[评分](#评分)）。2,939 框（v1.2）；除[参评模型](#参评模型)中注明的以外用 fp16。

| # | 模型 | 架构 | 参数量 | 得分 ↑ | CER % ↓ | EM % ↑ | EM NFKC % ↑ |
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

<details><summary>更多模型</summary>

| # | 模型 | 架构 | 参数量 | 得分 ↑ | CER % ↓ | EM % ↑ | EM NFKC % ↑ |
|---|---|---|---|---|---|---|---|
| – | ns3-98k † | AR | 131M | **97.72** | 2.78 | 93.16 | 92.92 |
| – | nar-small-R16 † △ | NAR | 54M | **94.85** | 6.38 | 85.20 | 84.96 |
| – | Hayai v2.5 Nova p384 | AR | 157M | **89.18** | 11.34 | 73.87 | 73.46 |
| – | Hayai v2.5 Nova p512 | AR | 157M | **88.94** | 11.59 | 73.02 | 72.61 |

**分板块完全匹配率**

| 模型 | 三家一致 (2,104) | 人工裁定 (835) | 拟声字 (1,802) | 手写 (1,019) | 调整过框 (72) |
|---|---|---|---|---|---|
| ns3-98k | 96.91 | 83.71 | 93.62 | 92.74 | 77.78 |
| nar-small-R16 | 92.11 | 67.78 | 85.46 | 85.57 | 65.28 |
| Hayai v2.5 Nova p384 | 82.98 | 50.90 | 70.31 | 79.49 | 52.78 |
| Hayai v2.5 Nova p512 | 82.84 | 48.26 | 69.92 | 77.72 | 45.83 |

</details>

- † 本评测集作者的模型（见[利益关联声明](#利益关联声明)）。
- 本评测作者发布的实验模型 ns3-98k 按 Hard 选点，列在“更多模型”中，用 FP16 运行。
- ‡ manga-ocr-ar-experimental：作者的实验性发布（ViT-B 编码器 + 2 层自回归解码器）。fp16 与 fp32 输出在 3,015 框中有 3,014 框相同。
- ¶ manga-ocr-base-CPT-flex：作者在 mangaOCR 基础上继续预训练的模型，详见 Read 榜单注释。
- ◇ 字符检测加学习到的阅读顺序，没有文本解码器。
- ◆ manga-ocr-charspot-v2（base、small、tiny、nano，2026-12-26 加入）：逐字检测模型的第二代（[发布包 2.2.0](https://github.com/muscgab/manga-ocr-charspot)；权重：[base](https://huggingface.co/muscgab/manga-ocr-charspot-v2-base), [small](https://huggingface.co/muscgab/manga-ocr-charspot-v2-small), [tiny](https://huggingface.co/muscgab/manga-ocr-charspot-v2-tiny), [nano](https://huggingface.co/muscgab/manga-ocr-charspot-v2-nano)）。输出取自各模型发布的 `model.onnx`（fp32），逐张识别，用发布包的 ONNX Runtime 后端在 CPU 上运行。停训和选发布断点时用过 Read v1.2（3,142 框）和本评测集固定的 500 框，这 500 框上的成绩略偏乐观。
- △ nar-small-R16：作者的实验模型（[muscgab/manga-ocr-nar-small](https://huggingface.co/muscgab/manga-ocr-nar-small/tree/r16) 的 `r16` 分支），列出但不排名。
- ※ PaddleOCR-VL-1.6 manga LoRA v6：[sorryhyun/paddleocr-vl-1.6-manga-lora](https://huggingface.co/sorryhyun/paddleocr-vl-1.6-manga-lora/tree/57e7c65024d753022299340b3b9b6aafc158a79b/v6) 的 `v6` 目录（commit 57e7c650），在 [PaddlePaddle/PaddleOCR-VL-1.6](https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6) 上微调；训练数据包括 Manga109-s 与 COO。2026-11-10 加入：在 Ascend 910B NPU 上以 bf16 运行，加载与生成用其模型卡的代码（每批 16 框、贪心解码、最多 80 个新 token；没有输出达到上限）。裁图与其他模型一样原样输入（其模型卡建议留 12% 边距）。
- § PaddleOCR-VL-1.6 manga LoRA v8_preview：[sorryhyun/paddleocr-vl-1.6-manga-lora](https://huggingface.co/sorryhyun/paddleocr-vl-1.6-manga-lora/tree/3ac66a6b855294f2916f23bda5b54b801bcebed7/v8_preview) 的 `v8_preview` 目录（commit 3ac66a6b），结构与 v6 相同、重新训练，另加两个 token（`♡`、`💢`）。2026-12-12 加入：在 RTX 4070 上以 fp16 运行（PyTorch 2.10，Transformers 5.5.3），加载与生成照模型卡代码（提示 `OCR:`、贪心、最多 80 个新 token；没有输出达到上限）。裁图与其他模型一样原样使用（模型卡建议最多 4 px 边距）。bf16 下为 94.70 / EM 86.04。
- \* LLM 识别器。三家一致的读法直接构成 2,104 个标签，人工审核时也展示了它们的读法，所以这几行只作参考、不排名。在 835 个人工裁定框上：GPT-6.1 Sol 得分 91.33 / EM 77.37，Claude Opus 5.5 79.58 / EM 49.46，GPT-6.1 Terra 73.40 / EM 41.92。
- PaddleOCR-VL-For-Manga（在 Read 榜单上）本版本未测。
- 准确率各列用 batch 1 的输出（PaddleOCR-VL-1.6 manga LoRA v6 为每批 16 框，见 ※）。EM NFKC：只做 Unicode NFKC 后的全匹配率，供参考。

### 各板块 EM

| 模型 | 三家一致 (2,104) | 人工裁定 (835) | 拟声字 (1,802) | 手写 (1,019) | 调整过框 (72) |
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

### 准确率

点击图表打开交互版（板块：全部 / 三家一致 / 人工裁定 / 拟声字 / 手写 / 调整过框）。勾选“更多模型”可查看实验模型和其他配置。

[![得分与参数量](figures/accuracy_params.png)](https://muscgab.github.io/JMangaBench_Hard/)

### 为什么不再列速度

原来列出的速度主要反映各家在加速实现上下了多少功夫，而不是模型本身：同样的权重、同一张 RTX 2080 Ti，作者的第一代 charspot base 模型（不在本榜单上）用 ONNX Runtime（fp32）每张裁图 15.2 ms，用专门为它写的 GPU 内核（fp16）是 3.7 ms（两个数字取自该模型的说明文档，计时用的裁图集合不同）。使用者多半把模型接进自己的程序和运行环境，这些数字预测不了他们实际得到的速度。本评测集和部分参评模型出自同一作者，而这些模型做过专门加速，这样比较对其他模型不公平。速度数据和速度图已于 2026-12-26 删除，含旧数据的最后一个版本见[提交 8625576](https://github.com/muscgab/JMangaBench_Hard/tree/8625576b42398835af01e2a7d2362b14efc16052)。

## 数据

### 来源

与 JMangaBench_Read 同一个页面池：独立画师在网上公开发布的黑白日文漫画页，为研究用途收集。来源类型与许可证沿用 [AnimeText](https://huggingface.co/datasets/deepghs/AnimeText)。

| 规则 | 取值 |
|---|---|
| 发布时间 | 2025-10-01 至 2026-10-01 |
| 画师 | 每位画师一页，共 1,327 位 |
| 颜色 | 黑白 |
| 内容分级 | general 1,813 框、sensitive 371、questionable 127、explicit 628 |
| 语言 | 日文 |
| 排除的画师 | 公开声明禁止转载或禁止 AI 使用的画师 |

内容分级是原页面的分级。部分原页面含成人内容；裁图只是紧贴文字的框，审核者在审核过的框中剔除了敏感裁图。

### 与 JMangaBench_Read 的关系

- 与 Read v1.3.3（主集和 SFX 集）没有共用的框；已在这两个集合里的框在选候选时就去掉了。
- 900 页在 Read 主集（v1.3.4）里也有框（其中 359 页属于 Read v1.2，541 页属于 v1.3），176 页在 Read SFX 集里有框。同一页上的不同框分属不同集合。

### 与 AnimeText 的重合

本评测集页面 ID 最小为 10,055,261。[AnimeText](https://huggingface.co/datasets/deepghs/AnimeText) 的图片 ID 最大为 8,475,567，[animetext-ocr](https://huggingface.co/datasets/JustANormalTinkerer/animetext-ocr) 的来源图片 ID 最大为 8,475,560，没有共用页面（数据集版本 2026-10-04）。

### 选框

下文判定规则和人工审核中的计数是构建 v1.0（3,015 框）时的数字，其他计数是 v1.2 的。见[版本记录](#版本记录)。

**1. 检测。** 沿用 Read 的候选池：AnimeText YOLO12x 检测器，置信度 ≥ 0.425，嵌套框保留较小的一个；general 页保留全部框，其他页最多随机保留 8 个框。

**2. 候选。** 候选池中经 GPT-6.1 Sol 初筛（Read 第 2 步）、且不在 Read v1.3.3 及其 SFX 集里的框。保留 Sol 收录或送审且画质可用的框；去掉文字被框截断、没有文字、禁止转载声明、签名、水印、宣传和非日文的框。

**3. 类别**（按 Sol 的角色和字体标签；数字为最终集中的框数）：

| 类别 | 框数 |
|---|---|
| 拟声词、标题和艺术字 | 2,329 |
| 特大拟声词和大标题（Read 作为大型装饰文字排除） | 185 |
| 艺术字或手写的场景文字（标志、招牌、屏幕） | 112 |
| 手写台词 | 248 |
| 其他手写文字（旁注、旁白、标牌） | 65 |

### 标注

**识别器。** 三个 LLM 各自独立读每一个候选框，使用相同的提示词、相同的输出格式和相同的四个图像工具：放大局部、旋转、增强（对比度、反色、二值化、锐化）、查看框周围的页面（只用于判断框的边界）。推理强度 high。除文字外，每家还给出备选读法、是否有歧义（及原因）、是否读不出、裁图是否为可用的单个文字框、视觉风格和方向。

| 识别器 | 读过的框 |
|---|---|
| GPT-6.1 Terra | 3,542 |
| GPT-6.1 Sol | 3,542 |
| Claude Opus 5.5 | 3,542（3,115 框经 API，427 框由 Claude Code 用相同提示词和工具完成） |

**转写规则**（给识别器的规则，审核时同样执行）：

- 按阅读顺序写框内的字；不加空格和换行；不按剧情语境改字。
- 大小假名、重复字符、长音符和标点按画面原样写。
- 文字行里的符号不论大小都转写（`♡`、`☆`、`♪`、`!?`、箭头）；漂浮在文字行外的装饰不转写；只有装饰的框删除。
- 不转写注音假名。没有浊音形式的假名加浊点时，写作原字加 `゛`（30 个标签）。
- 圆圈写 `○`，`〇` 只用于汉字数字零。

**唯一公认读法。** 两个及以上不同的字符串都能同样解释图像时删除该框，例如分不清大小假名的元音感叹词。识别器之间读法不一致本身不是删除理由，这类框交给人工裁定。

**判定规则。**

| 情况 | 结果 | 框数 |
|---|---|---|
| 两家及以上标为有歧义或读不出，多数原因为"假名大小" | 删除 | 125 |
| 两家及以上判定裁图不可用 | 删除 | 87 |
| 三家读法归一化后完全一致，Terra 和 Sol 都没有标记 | 采用一致读法（Sol 的写法） | 2,161 |
| 其余所有框 | 人工审核 | 1,169 |
| — 审核后保留 | 人工裁定的标签 | 854 |
| — 审核后删除（没有唯一公认读法） | 删除 | 315 |

2,161 个一致框中有 276 个只有 Opus 一家标记。

**人工审核。** 审核队列中的每一框都由同一位审核者裁定，分六段：

| 段 | 保留 / 审核 |
|---|---|
| 三家读法一致，有识别器标记 | 78 / 99 |
| 两家一致，有识别器标记 | 304 / 412 |
| 三家读法都不同，有识别器标记 | 150 / 271 |
| 三家读法都不同，没有标记 | 26 / 32 |
| 符号规则复核（符号是否在文字行里） | 63 / 80 |
| 两家一致，没有标记 | 233 / 275 |

审核界面展示裁图、框周围的页面和三家读法（另附 Sol 早先初筛时的读法），从不展示 OCR 模型的输出。两家读法一致时预填该读法。审核者可以选一个读法、输入新读法、调整框或删除该框。854 个保留标签中，与三家读法都相同的 99 个，与两家相同的 498 个，与一家相同的 189 个，与三家都不同的 68 个。

**调整过的框。** v1.0 的 75 个保留框（v1.2 剩 72 个）的检测框截掉了部分文字或框进了无关文字，审核者重画了框，并从整页按新框重新裁图。`gt.jsonl` 同时保留最终框（`xyxy`）和检测框（`xyxy_yolo`）。

**重复文字。** 同一页上画了多次的相同文字作为不同的框分别保留：235 组，530 框。

### 板块

| 板块 | 定义 | 框数 |
|---|---|---|
| all | 全部框 | 2,939 |
| agreed | 三家读法一致，标签未逐框核对 | 2,104 |
| human | 人工裁定的标签（v1.0 审核、v1.1 与 v1.2 复核） | 835 |
| box adjusted | 审核时重画了框 | 72 |
| sfx lettering | 三家视觉风格的多数票 | 1,802 |
| handwritten | 同上 | 1,019 |
| decorative font | 同上 | 73 |
| printed | 同上 | 50 |
| vertical / horizontal / curved or diagonal | 方向的多数票 | 1,786 / 664 / 487（另有 2 框 mixed） |

标签都很短：中位数 3 字，5 字及以上的 552 框，最长 32 字。

### 开发用途说明

- 页面池和本评测集的图片都没有用于训练作者的模型。这些页面是否也出现在训练用的其他公开漫画合集中，未做检查。charspot v2 用到的私有漫画语料也没有和本评测集做整页去重，对它不能排除少量页面重合。
- 19 个框曾在作者的"Sol 手写"开发集中（见 Read 的 README），另有 493 页与该开发集共页（框不同）。
- 页面池的汇总统计用于设计作者的合成训练数据（见 Read 的 README）。
- 构建过程中，作者在一份 2,693 框的快照（2026-11-01）上跑过自己的模型和其他模型，用于检查标签。没有在这份快照上训练、选择或调整任何模型。
- charspot v2（◆）：本评测集固定的 500 框和 Read v1.2 的 3,142 框被用来决定何时停训、发布哪个断点。

## 评分

预测和标签都用 **RIN v1.2** 归一化，规则与 Read v1.3.4 相同（[Read：评分](https://github.com/muscgab/JMangaBench_Read/blob/main/README_zh.md#评分)）。标签同时保存原文（`text`）和归一化后的文字（`text_rin`）。

**指标**

- 得分（排名指标）：所有框上 1 − 归一化编辑距离的平均值（ICDAR 2019 ReCTS），乘以 100。与 Read 不同，这里不分印刷体和非印刷体，因为 98% 的框都不是印刷体。

$$s_i = 1 - \frac{\mathrm{ED}(p_i, g_i)}{\max(|p_i|, |g_i|)}, \qquad \text{得分} = \frac{100}{N}\sum_i s_i$$

- CER：编辑距离总和 / 标签总字数。
- EM：完全匹配的框所占比例。

## 参评模型

| 模型 | 权重 | 设置 |
|---|---|---|
| manga-ocr-ar-experimental † | [muscgab/manga-ocr-ar-experimental](https://huggingface.co/muscgab/manga-ocr-ar-experimental)，标签 `ema106k` | fp16；随模型发布的推理代码（解码步用 CUDA graph） |
| ns3-98k † | [ns3-98k](https://huggingface.co/muscgab/manga-ocr-ar-experimental/tree/ns3-98k) | FP16，编码与解码 CUDA Graph |
| Hayai v2.7 Supernova auto | [Supernova](https://huggingface.co/JustANormalTinkerer/hayai-ocr-v2.7-supernova/tree/d57661b3e03e3b60f2814a1c039b31e06091f8b0) | 模型卡默认的 `max_patches="auto"`，模型自带的生成代码，FP16 CUDA Graph；2026-12-26 时的权重 |
| manga-ocr-base-CPT-flex † | [muscgab/manga-ocr-base-CPT-flex](https://huggingface.co/muscgab/manga-ocr-base-CPT-flex) | 编码器 fp16，解码器 fp32；发布包的 CUDA 路径 |
| manga-ocr-nar-small † | [muscgab/manga-ocr-nar-small](https://huggingface.co/muscgab/manga-ocr-nar-small) | fp16；随模型发布的 CUDA 后端 |
| manga-ocr-nar-small-distil † | [muscgab/manga-ocr-nar-small-distil](https://huggingface.co/muscgab/manga-ocr-nar-small-distil) | fp16 模拟 int8；随模型发布的 CUDA 后端 |
| manga-ocr-charspot-small † | [muscgab/manga-ocr-charspot-small](https://huggingface.co/muscgab/manga-ocr-charspot-small) | fp32；随模型发布的 CUDA 后端 |
| manga-ocr-charspot-nano † | [muscgab/manga-ocr-charspot-nano](https://huggingface.co/muscgab/manga-ocr-charspot-nano) | 稠密网络 fp16；随模型发布的 CUDA 后端 |
| manga-ocr-charspot-v2-base † ◆ | [muscgab/manga-ocr-charspot-v2-base](https://huggingface.co/muscgab/manga-ocr-charspot-v2-base) | fp32；发布包 2.2.0 的 `model.onnx`，ONNX Runtime（CPU）；逐张识别 |
| manga-ocr-charspot-v2-small † ◆ | [muscgab/manga-ocr-charspot-v2-small](https://huggingface.co/muscgab/manga-ocr-charspot-v2-small) | fp32；发布包 2.2.0 的 `model.onnx`，ONNX Runtime（CPU）；逐张识别 |
| manga-ocr-charspot-v2-tiny † ◆ | [muscgab/manga-ocr-charspot-v2-tiny](https://huggingface.co/muscgab/manga-ocr-charspot-v2-tiny) | fp32；发布包 2.2.0 的 `model.onnx`，ONNX Runtime（CPU）；逐张识别 |
| manga-ocr-charspot-v2-nano † ◆ | [muscgab/manga-ocr-charspot-v2-nano](https://huggingface.co/muscgab/manga-ocr-charspot-v2-nano) | fp32；发布包 2.2.0 的 `model.onnx`，ONNX Runtime（CPU）；逐张识别 |
| nar-small-R16 † | [muscgab/manga-ocr-nar-small 的 `r16` 分支](https://huggingface.co/muscgab/manga-ocr-nar-small/tree/r16) | fp16；该分支上的 CUDA 后端 |
| Preview † | [muscgab/manga-ocr-nar-preview](https://huggingface.co/muscgab/manga-ocr-nar-preview) | fp16 |
| Hayai v2.1 | [JustANormalTinkerer/hayai-ocr-v2](https://huggingface.co/JustANormalTinkerer/hayai-ocr-v2)（main 分支 = v2.1） | 256 patches；贪心解码；fp16 |
| Hayai v2.5 Nova | [JustANormalTinkerer/hayai-ocr-v2.5-nova](https://huggingface.co/JustANormalTinkerer/hayai-ocr-v2.5-nova) | 256 / 384 / 512 patches；其余同上 |
| baberuOCR v1.2 | [genshiai-daichi/baberu-ocr](https://huggingface.co/genshiai-daichi/baberu-ocr)，标签 `v1.2` | fp16；README 的生成设置，只把新 token 上限改为 128 |
| PaddleOCR-VL-1.6 manga LoRA v8_preview § | [sorryhyun/paddleocr-vl-1.6-manga-lora](https://huggingface.co/sorryhyun/paddleocr-vl-1.6-manga-lora/tree/3ac66a6b855294f2916f23bda5b54b801bcebed7/v8_preview) 的 `v8_preview` 目录，commit `3ac66a6b` | fp16（先以 bf16 合并再转换）；模型卡代码：合并 LoRA，载入 `lm.safetensors`，再写入 `vocab.safetensors` 中 `♡` / `💢` 两行；提示 `OCR:`；贪心；最多 80 个新 token；左填充 |
| PaddleOCR-VL-1.6 manga LoRA v6 ※ | [sorryhyun/paddleocr-vl-1.6-manga-lora](https://huggingface.co/sorryhyun/paddleocr-vl-1.6-manga-lora/tree/57e7c65024d753022299340b3b9b6aafc158a79b/v6) 的 `v6` 目录，commit `57e7c650` | Ascend 910B 上 bf16；模型卡代码：PEFT 合并 LoRA 后加载 `lm.safetensors`；提示词 `OCR:`；贪心解码；最多 80 个新 token；按裁图面积排序每批 16 框、左填充 |
| mangaOCR | [kha-white/manga-ocr-base](https://huggingface.co/kha-white/manga-ocr-base) | fp16；其余为包的默认设置 |

## 利益关联声明

manga-ocr-ar-experimental、manga-ocr-nar-small、nar-small-R16、manga-ocr-nar-small-distil、manga-ocr-charspot-small、manga-ocr-charspot-nano、manga-ocr-charspot-v2-base / small / tiny / nano、manga-ocr-base-CPT-flex 和 Preview 是本评测集作者的模型。

- 标签来自三个第三方 LLM 和人工审核。v1.0 的审核界面只展示 LLM 读法，不展示任何 OCR 模型的输出。v1.1 复核时展示了问题清单里一个 OCR 模型的读法和建议修正。v1.2 复核时，折叠面板里可以看到两个 OCR 模型的读法，其中一个是作者的模型（见[版本记录](#版本记录)）。
- 选框和 v1.0 标注都没有用到任何 OCR 模型的输出。v1.1 复核的 80 个框是按一个 OCR 模型的读法与标签不同挑出来的。v1.2 复核的框，有一部分是按 OCR 模型（包括作者的模型）的读法与标签不同挑出来的。
- 所有模型的预测和评分脚本都公开。

## 局限

- 2,104 个一致标签没有经人工逐框核对。随机抽查只由模型做过：v1.2 时 Gemini 4 Neon 读了随机抽的 100 框，一个也没有标记。
- v1.0 审核队列的 1,169 框、v1.1 复核的 80 框和 v1.2 复核的 113 框都由同一个人审核。两家读法一致时预填了该读法。
- "唯一公认读法"的删除规则由 LLM 标记和一位审核者执行；换一位审核者，界线可能不同，尤其是大小假名和重复符号。
- 审核时展示了 LLM 读法，所以即使在人工裁定的框上，LLM 各行也偏高。
- 候选来自 GPT-6.1 Sol 的初筛；它判为读不出或破损的框不在集中。
- 除 72 个人工重画的框外，所有框由同一个检测器（AnimeText YOLO12x）裁出。
- 标签很短（中位数 3 字），每框对 EM 的影响是整格的，几个字就能决定得分。
- 只有一种来源（近期同人和原创作品）。

## 使用方法

```bash
pip install regex
python eval/score.py --pred my_preds.jsonl --name my_model --out results/my_model.json
```

`my_preds.jsonl`：每框一行，`{"key": "10055261_6", "pred": "グイッ"}`。缺失的 key 按空预测计。

| 位置 | 内容 |
|---|---|
| `data/gt.jsonl` | 标签与元数据，2,939 框（v1.2） |
| `data/changes_v1.2.jsonl` | v1.2 人工决定的 113 框，字段与下一行相同 |
| `data/changes_v1.1.jsonl` | v1.1 复核的 80 框：处理方式（`relabel` 改标签 / `remove` 删除 / `keep` 保留）、新旧标签 |
| `data/llm_readings.jsonl` | 每框的三家 LLM 读法 |
| `data/predictions/` | 所有参评模型的输出（batch 1；PaddleOCR-VL-1.6 manga LoRA v6 为每批 16 框）。`lat_ms` 字段是存档的测速记录 |
| `eval/` | 评分脚本和 RIN 归一化代码 |
| `speed/` | 测速脚本（存档，不再更新） |
| `results/` | 各模型原始测速结果（存档，不再更新） |
| `figures/`、`docs/` | 图表脚本、静态图和交互式榜单 |
| [Hugging Face](https://huggingface.co/datasets/muscgab/JMangaBench_Hard) / [ModelScope](https://www.modelscope.cn/datasets/muscgab/JMangaBench_Hard) | 原分辨率裁图：`crops/<key>.png`，附 `crops/metadata.jsonl`（两处都是 v1.2；Hugging Face 有全部 2,939 张裁图，ModelScope 有 2,910 张，另外 29 张被平台审核撤下） |

`gt.jsonl` 字段：`key`、`file`、`text`、`text_rin`、`n_chars`、`review`（`consensus` / `human`）、`box_edited`、`xyxy`、`xyxy_yolo`、`crop_wh`、`page_id`、`box`、`rating`、`visual_style`、`orientation`、`sol_role`、`sol_font`、`review_sec`。

仅用于评测，请勿用于训练。

## 版本记录

**v1.2（2026-12-26）。** 重新检查了标签，由人工决定 113 框：改正 7 个标签，删除 41 框，保留 65 框。全集从 2,980 框变为 2,939 框（三家一致 2,104，人工裁定 835），来自 1,327 页。改正和保留的 72 框从 v1.2 起计为人工裁定（其中 5 框原属三家一致）。RIN 和全部预测不变，所有成绩重新计算。

- 查了哪些框：按规则挑出的 512 框，加上从其余框中随机抽的 100 框。满足任一条就挑出：五个 OCR 模型中有两个以上读法相同、且与标签不同；三个最强的模型没有一个同意标签；这三个中有一个与标签只差大小假名或标点；三家 LLM 中有两家的读法只差大小假名或标点。五个模型是 Hayai v2.7 Supernova、PaddleOCR-VL-1.6 manga LoRA v8_preview、charspot v2 base 的一个开发断点（以上为最强的三个）、mangaOCR 和 baberuOCR。v1.1 复核过的 80 框不再查。
- Gemini 4 Neon 先看裁图独立读一遍，再看标签，然后建议保留、改正或删除。随机抽的 100 框它一个也没有标记。Claude Opus 5.6 重读了被标记的框，另外还读了 87 个未被标记的框（Gemini 自己第一遍的读法与标签不同，或 manga-ocr-charspot-v2-base 与 Hayai v2.7 读法相同且与标签不同）。另有 8 个中文文字框也加进了清单。
- 审核页面显示裁图、周围画面、现有标签和一个默认的建议；Gemini、manga-ocr-charspot-v2-base、Hayai v2.7 的读法放在折叠面板里。113 框中有 70 框审核人采纳了建议。不止一种读法说得通、裁图不可用，或文字是中文（14 框）的，予以删除。
- 各 OCR 模型的 EM 上升 0.30–0.87 个百分点，Preview 升到 Hayai v2.5 Nova p256 之前。模型本身没有变；每个 OCR 模型的上升大部分来自删框：删除的 41 框里，原来判 manga-ocr-charspot-v2-base 答错的有 27 框，Hayai v2.7 有 18 框，mangaOCR 有 37 框。被复核的框有一部分是按 OCR 模型（包括作者自己的模型）的读法挑出来的，所以这次改动对读法与它们相近的模型更有利。
- 这次检查会有遗漏。作为测试，Gemini 还读了 v1.1 复核过的 72 框，配的是 v1.0 的旧标签：v1.1 改正过的 37 个标签它标出 24 个，v1.1 删除的 35 框它标出 17 框。
- `data/changes_v1.2.jsonl` 列出这 113 框及其新旧标签。v1.1 的标签与成绩：commit `d579f50`。

**2026-12-26（v1.1，Hayai v2.7）。** Hayai v2.7 Supernova 用现在公开的权重（[`d57661b`](https://huggingface.co/JustANormalTinkerer/hayai-ocr-v2.7-supernova/tree/d57661b3e03e3b60f2814a1c039b31e06091f8b0)）和模型卡默认的 `max_patches="auto"` 重跑：得分 96.76 → 97.03，CER 4.14 → 3.34，EM 90.70 → 91.28。原来那行用的是 [`517bdee`](https://huggingface.co/JustANormalTinkerer/hayai-ocr-v2.7-supernova/tree/517bdeeb64b68c08939e12f7211e99943c1e1640) 的权重和 256 patch，预测文件仍在 `data/predictions/`。

**2026-12-26（v1.1，模型）。** 新增 manga-ocr-charspot-v2-base、-small、-tiny、-nano（只测准确率；`model.onnx`，fp32，CPU）。README 和网页删去速度列、测速章节和速度图（原因见上文），图改为得分对参数量。`speed/` 与 `results/` 保留存档。框、标签和评分不变。

**v1.1（2026-12-12）。** 一份外部问题清单指出 80 个框的标签与某个 OCR 模型的读法不同；清单里的读法与 Hayai v2.7 Supernova p256 在其中 69 框上完全相同。审核者对照裁图逐框裁定；审核页面同时展示清单里的 OCR 读法和建议修正（65 框有建议），并把建议修正预填为新标签。结果：改正标签 37 个（其中 36 个与建议相同），删除 35 框，标签不变 8 个。保留的 45 框从 v1.1 起计为人工裁定（其中 11 框原属三家一致）。全集从 3,015 框变为 2,980 框（三家一致 2,130，人工裁定 850），来自 1,337 页。所有成绩都用原有模型输出在 v1.1 上重算，没有重跑模型；速度仍是在 v1.0 的 3,015 张裁图上测得的结果。

- 只复核了按一个模型的读法挑出的框，所以这次修正对该模型以及读法与它相近的模型最有利；该模型读法与标签相同的错误标签不会被这份清单发现。
- `data/changes_v1.1.jsonl` 列出这 80 框及其新旧标签。
- Hugging Face 和 ModelScope 现在都是 v1.2。ModelScope 的平台审核撤下了 2,939 张裁图中的 29 张，算整卷成绩请用 Hugging Face。
- v1.0 的标签与成绩：commit `e6c1d4e`。

## 纠错

发现任何错误（标签错误、不该收录的框、评分问题），欢迎[提 issue](https://github.com/muscgab/JMangaBench_Hard/issues)。修正会进入下一个版本。

## 许可证

数据和代码均采用 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)。

## 引用

```bibtex
@misc{jmangabench_hard,
  title  = {JMangaBench\_Hard: Sound Effects, Stylised Lettering and Handwriting in Japanese Manga OCR},
  year   = {2026},
  url    = {https://github.com/muscgab/JMangaBench_Hard}
}
```
