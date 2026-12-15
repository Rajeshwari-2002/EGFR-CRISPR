#!/usr/bin/env python3
"""Draw the two shortlisted guides on EGFR exon 11 from the committed tables.

Strand, PAM position and cut site are all read from the result tables, so the
figure cannot drift out of sync with the analysis.

Run from the repository root:

    python scripts/make_figure.py
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.patches import FancyArrow, Rectangle  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
TABLES = ROOT / "results" / "tables"
OUT = ROOT / "results" / "figures" / "EGFR_exon11_guide_sites.png"

final = pd.read_csv(TABLES / "Module1_final_EGFR_guide_candidates.csv")
design = pd.read_csv(TABLES / "EGFR_candidate_gRNAs.csv").set_index("guide_id")

COLOURS = ["#4682B4", "#FF8C00", "#2E8B57", "#9467BD"]
exon_start = int(design.loc[final["guide_id"].iloc[0], "exon_start"])
exon_end = int(design.loc[final["guide_id"].iloc[0], "exon_end"])

fig, ax = plt.subplots(figsize=(12, 4.2))
ax.add_patch(Rectangle((exon_start - 0.5, 2.6), exon_end - exon_start + 1, 0.35,
                       color="lightgrey"))

for row_index, guide in final.reset_index(drop=True).iterrows():
    g = design.loc[guide["guide_id"]]
    y = 1.7 - 1.3 * row_index
    colour = COLOURS[row_index % len(COLOURS)]
    spacer = (int(g["spacer_start"]), int(g["spacer_end"]))
    pam = (int(g["pam_start"]), int(g["pam_end"]))
    strand = g["pam_strand"]  # strand carrying the NGG PAM (= strand of the guide sequence)

    ax.add_patch(Rectangle((spacer[0] - 0.5, y - 0.15), spacer[1] - spacer[0] + 1, 0.3, color=colour))
    ax.add_patch(Rectangle((pam[0] - 0.5, y - 0.15), pam[1] - pam[0] + 1, 0.3,
                           facecolor="white", edgecolor=colour, hatch="///", linewidth=1.5))

    # arrow runs 5'->3' along the guide: left-to-right for '+', right-to-left for '-'
    if strand == "+":
        ax.add_patch(FancyArrow(spacer[0], y + 0.32, spacer[1] - spacer[0], 0, width=0.02,
                                head_width=0.12, head_length=1.5, length_includes_head=True, color="black"))
    else:
        ax.add_patch(FancyArrow(spacer[1], y + 0.32, -(spacer[1] - spacer[0]), 0, width=0.02,
                                head_width=0.12, head_length=1.5, length_includes_head=True, color="black"))

    cut = int(guide["predicted_cut_genomic"]) + 0.5  # cut falls after this base
    ax.plot([cut, cut], [y - 0.3, y + 0.3], linestyle="--", color="black", linewidth=1.5)
    ax.text(cut, y - 0.42, f"cut after {int(guide['predicted_cut_genomic']):,}",
            ha="center", va="top", fontsize=8)
    ax.text(exon_start - 2, y, f"{guide['guide_id']}\n({strand} strand, PAM {g['pam']})",
            ha="right", va="center", fontsize=9)

ax.set_xlim(exon_start - 3, exon_end + 3)
ax.set_ylim(-1.3, 3.1)
ax.set_yticks([])
for side in ("left", "right", "top"):
    ax.spines[side].set_visible(False)
ax.set_xlabel("GRCh38 chr7 coordinate (1-based)")
ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{int(v):,}"))
ax.set_title("EGFR exon 11: shortlisted SpCas9 guides, PAMs (hatched) and predicted cut sites")
ax.legend(handles=[Rectangle((0, 0), 1, 1, facecolor="grey", label="Spacer (20 nt)"),
                   Rectangle((0, 0), 1, 1, facecolor="white", edgecolor="grey", hatch="///", label="PAM (NGG)")],
          loc="upper center", bbox_to_anchor=(0.5, -0.18), frameon=False, fontsize=9, ncol=3)
ax.text((exon_start + exon_end) / 2, 2.775, "EGFR exon 11 (canonical CDS segment)",
        ha="center", va="center", fontsize=9)
fig.subplots_adjust(left=0.2, bottom=0.3, top=0.9)
OUT.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(OUT, dpi=150)
print("Saved", OUT)
