#!/usr/bin/env python3
"""Re-derive the headline Module 1 numbers from the committed result files.

This needs only the files in ``results/`` (no genome or GTF), so anyone can
check the shortlist without downloading ~3 GB of reference data.

Run from the repository root:

    python scripts/verify_results.py
"""
from pathlib import Path
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
TABLES = ROOT / "results" / "tables"
OFFTARGET = ROOT / "results" / "off_target" / "EGFR_CasOFFinder_results.txt"

# Same criteria as the notebook (step 9).
GC_RANGE = (40, 70)
MIN_TRANSCRIPT_COVERAGE = 81.82  # 9 of 11 protein-coding transcripts

failures = []


def check(label, observed, expected):
    ok = observed == expected
    print(f"[{'OK' if ok else 'FAIL'}] {label}: {observed}" + ("" if ok else f" (expected {expected})"))
    if not ok:
        failures.append(label)


guides = pd.read_csv(TABLES / "EGFR_guides_transcript_conservation.csv")
validation = pd.read_csv(TABLES / "EGFR_guide_sequence_validation.csv")
final = pd.read_csv(TABLES / "Module1_final_EGFR_guide_candidates.csv")

hits = pd.read_csv(
    OFFTARGET,
    sep="\t",
    header=None,
    names=["query", "chromosome", "position", "matched_sequence", "strand", "mismatches"],
)
hits["guide_sequence"] = hits["query"].str[:20]
counts = (
    hits.groupby(["guide_sequence", "mismatches"]).size().unstack(fill_value=0)
    .reindex(columns=[0, 1, 2, 3], fill_value=0)
)
counts.columns = ["exact", "mm1", "mm2", "mm3"]
guides = guides.merge(counts, left_on="guide_sequence", right_index=True, how="left", validate="one_to_one")
guides[["exact", "mm1", "mm2", "mm3"]] = guides[["exact", "mm1", "mm2", "mm3"]].fillna(0).astype(int)

check("candidate guides", len(guides), 478)
check("guides passing all sequence/PAM/coordinate checks", int(validation["all_checks_pass"].sum()), 478)
check("guides searched by Cas-OFFinder", hits["query"].nunique(), 478)
check("guides with >1 exact genomic match", int((guides["exact"] > 1).sum()), 1)

preliminary = guides[
    (guides["exact"] == 1) & (guides["mm1"] == 0)
    & guides["GC_percent"].between(*GC_RANGE)
]
check("preliminary shortlist (unique exact hit, no 1-mm hit, GC 40-70%)", len(preliminary), 373)

stringent = preliminary[
    (preliminary["transcript_coverage_percent"] >= MIN_TRANSCRIPT_COVERAGE)
    & (preliminary["mm2"] == 0) & (preliminary["mm3"] == 0)
    & (~preliminary["homopolymer_warning"]) & (~preliminary["polyT_warning"])
]
check("stringent shortlist", sorted(stringent["guide_id"]), ["EGFR_gRNA_0153", "EGFR_gRNA_0155"])
check("matches Module1_final table", sorted(final["guide_id"]), sorted(stringent["guide_id"]))

if failures:
    print(f"\n{len(failures)} check(s) failed.")
    sys.exit(1)
print("\nAll checks passed.")
