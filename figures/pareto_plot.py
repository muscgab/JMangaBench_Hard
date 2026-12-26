"""JMangaBench_Hard static chart: score vs parameter count (log axis), same style as JMangaBench_Read. Reads
interactive_data.json. Models flagged "more" are left out. Points below the y range are drawn at the edge as a triangle.
  accuracy_params.png"""
import json
from pathlib import Path
import matplotlib
from textwrap import fill
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, FixedFormatter, NullLocator

D = Path(__file__).resolve().parent
plt.rcParams["font.family"] = ["Helvetica Neue", "Arial", "sans-serif"]
SURF, INK, INK2, MUTED, GRID = "#fcfcfb", "#0b0b0b", "#52514e", "#a3a29c", "#e9e8e3"
COL = {"ours": "#2a78d6", "hayai": "#eb6834", "other": "#8a8984"}
NAME = {"ours": "By the authors", "hayai": "Hayai family (AR)", "other": "Other"}
SHORT = {"PaddleOCR-VL-1.6 manga LoRA v6": "PaddleOCR-VL LoRA v6", "Hayai v2.7 Supernova auto": "Supernova auto", "Hayai v2.5 Nova p256": "Nova p256", "Hayai v2.5 Nova p384": "Nova p384", "Hayai v2.5 Nova p512": "Nova p512",
         "PaddleOCR-VL-1.6 manga LoRA v8_preview": "PaddleOCR-VL LoRA v8_preview"}
rows = [r for r in json.load(open(D / "interactive_data.json")) if not r["more"]]
for r in rows: r["label"] = SHORT.get(r["name"], r["name"])
SUB = "JMangaBench_Hard v1.2  ·  2,939 text boxes"

MOCR = next(r["score"] for r in rows if r["id"] == "manga_ocr")
XT = [1, 2, 5, 10, 20, 50, 100, 200, 500, 1000]
YLIM, YT = (80, 98.6), list(range(80, 99, 2))
V = "charspot_v2_"
# label offsets in points
LAB = {V + "base": (-10, 22), V + "small": (-22, 20), V + "tiny": (-30, 8), V + "nano": (24, -10),
       "hayai_supernova_auto": (20, 16), "ar_exp": (-10, -22), "paddleocr_vl_1_6_manga_lora_v8_preview": (-20, 20),
       "paddleocr_vl_1_6_manga_lora_v6": (-22, -18), "cpt_flex": (-8, 24), "nar_small": (-22, -16), "charspot_small": (-30, 14),
       "hayai_nova_p256": (-22, -10), "preview": (22, 4), "nar_small_distil": (-26, -12), "charspot_nano": (20, -14),
       "hayai_v2": (24, -8), "baberu_v12": (-24, -12), "manga_ocr": (20, 16)}

front = sorted((r for r in rows if not any(q is not r and q["params_m"] <= r["params_m"] and q["score"] >= r["score"] for q in rows)), key=lambda r: r["params_m"])
fig, ax = plt.subplots(figsize=(11, 7.2), facecolor=SURF)
ax.set_facecolor(SURF); ax.set_xscale("log"); ax.set_xlim(1, 1500); ax.set_ylim(*YLIM)
ax.plot([r["params_m"] for r in front], [max(r["score"], YLIM[0]) for r in front], color=INK2, lw=1.3, zorder=2, solid_capstyle="round")
for g in ["ours", "hayai", "other"]:
    S = [r for r in rows if r["group"] == g and r["score"] >= YLIM[0]]
    ax.scatter([r["params_m"] for r in S], [r["score"] for r in S], s=46, color=COL[g], edgecolors=SURF, linewidths=1.4, zorder=3, label=NAME[g])
for r in rows:
    dx, dy = LAB.get(r["id"], (22, 16)); x, y, txt = r["params_m"], r["score"], r["label"]
    if y < YLIM[0]:
        y = YLIM[0]
        ax.scatter([x], [y], marker="v", s=70, color=COL[r["group"]], edgecolors=SURF, linewidths=1.2, zorder=3, clip_on=False)
        txt = f"{r['label']}  (score {r['score']:.1f}, below range)"
    ax.annotate(txt, (x, y), xytext=(dx, dy), textcoords="offset points", fontsize=10, color=INK, zorder=4,
                ha="left" if dx >= 0 else "right", va="center", arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.7, shrinkA=2, shrinkB=4))
ax.xaxis.set_major_locator(FixedLocator(XT)); ax.xaxis.set_major_formatter(FixedFormatter([f"{t:,}" for t in XT])); ax.xaxis.set_minor_locator(NullLocator())
ax.yaxis.set_major_locator(FixedLocator(YT))
ax.grid(True, color=GRID, lw=0.8); ax.set_axisbelow(True)
for s in ["top", "right", "left"]: ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color("#c3c2b7"); ax.tick_params(colors=INK2, labelsize=10.5, length=0, pad=6)
ax.set_xlabel("Parameters (millions, log scale)   ←  smaller", color=INK2, fontsize=11, labelpad=10)
ax.set_ylabel("Score  (mean 1 − NED, all boxes)", color=INK2, fontsize=11, labelpad=10)
fig.text(0.07, 0.95, "Accuracy vs. parameters", fontsize=18, color=INK); fig.text(0.07, 0.912, SUB, fontsize=11, color=INK2)
ax.legend(loc="lower left", bbox_to_anchor=(0, 0.06), frameon=False, fontsize=10, labelcolor=INK2, handletextpad=0.4)
note = (f"Scores from batch = 1 outputs. mangaOCR ({MOCR:.2f}) is below the axis range. LLM readers have no published parameter count and are listed in the table only.\n"
        "Pareto frontier: " + ", ".join(r["name"] for r in front) + ".")
fig.text(0.07, 0.008, "\n".join(fill(line, width=136) for line in note.splitlines()), fontsize=8.5, color=INK2)
fig.subplots_adjust(left=0.08, right=0.93, top=0.865, bottom=0.165)
fig.savefig(D / "accuracy_params.png", dpi=170, facecolor=SURF); plt.close(fig)
print("ok")
