# EGFR-CRISPR

**Computational design and genome-wide specificity assessment of SpCas9 guide RNAs targeting the human *EGFR* coding sequence**

![Shortlisted guides on EGFR exon 11](results/figures/EGFR_exon11_guide_sites.png)

## Overview

This project designs candidate SpCas9 guide RNAs against the coding sequence of human *EGFR* (GRCh38, Ensembl release 115), screens them for genome-wide off-target matches with Cas-OFFinder, and prioritises a short list using transparent, separately reported criteria. It also maps the shortlisted guides to exon and protein coordinates and simulates the reading-frame consequences of small deletions.

**Research question:** can candidate SpCas9 guides targeting the *EGFR* CDS be identified computationally and assessed for sequence properties, transcript coverage and potential genome-wide off-target matches?

| | |
|---|---|
| Gene | *EGFR* (`ENSG00000146648`), chromosome 7 |
| Transcript | Ensembl canonical `ENST00000275493` (3,630 bp CDS, 1,210 aa) |
| Genome / annotation | GRCh38 primary assembly, Ensembl release 115 |
| Nuclease | SpCas9, 5'-NGG-3' PAM, 20-nt spacer |
| Off-target search | Cas-OFFinder, up to 3 mismatches, no bulges |

## Key results

| Stage | Guides |
|---|---:|
| NGG-adjacent 20-mers lying wholly inside a canonical CDS segment | 478 |
| One exact genomic match, no 1-mismatch hit, GC 40–70 % | 373 |
| Plus: ≥ 9 of 11 protein-coding transcripts, no 2- or 3-mismatch hit, no homopolymer ≥ 4 / poly-T | **2** |

| Guide | Spacer (5'→3') | PAM | PAM strand | GC | Transcript coverage | Predicted cut (chr7) | Approx. amino acid |
|---|---|---|:-:|--:|--:|--:|--:|
| EGFR_gRNA_0153 | `TCCTGCCGCGTATGATTTCT` | AGG | – | 50 % | 81.82 % | 55,157,726 | 424 |
| EGFR_gRNA_0155 | `ACCTAGAAATCATACGCGGC` | AGG | + | 50 % | 81.82 % | 55,157,736 | 427 |

Both guides target overlapping sequence in exon 11, with cut sites 10 bp apart. In the hypothetical deletion simulation, 1, 2, 4 and 5 bp deletions at either cut site shift the reading frame and create an early stop codon; 3 and 6 bp deletions stay in frame. EGFR_gRNA_0351 was excluded because it has a second exact genomic match, inside the *ERBB3* coding sequence.

Full results and limitations: [`docs/module1_results_and_limitations.md`](docs/module1_results_and_limitations.md).

## Important interpretation limits

* The shortlisted guides are **computationally prioritised candidates, not validated reagents**.
* GC content and homopolymer length are simple descriptors, **not** on-target activity predictions. The notebook prepares inputs for Rule Set 3 and DeepHF but does **not** compute activity scores.
* Cas-OFFinder hits are potential sequence matches, not proof of cleavage. The search covers NGG PAMs, up to 3 mismatches and no bulges, against the reference genome only (no population variants).
* Transcript coverage describes annotation, not expression in any cell type.
* The deletion simulation illustrates reading-frame effects; it does not estimate how often any repair outcome occurs.
* No experimental work was performed.

## Repository structure

```
EGFR-CRISPR/
├── notebooks/
│   └── 01_EGFR_CRISPR_Guide_Design.ipynb   # the full analysis, step by step
├── scripts/
│   ├── verify_results.py                   # re-derives the headline numbers from results/ (no genome needed)
│   └── make_figure.py                      # draws the guide / cut-site figure from the saved tables
├── results/
│   ├── tables/                             # all CSV outputs (candidates, QC, coverage, final shortlist, ...)
│   ├── off_target/                         # Cas-OFFinder input and raw output
│   └── figures/
├── data/reference/                         # downloaded reference files (git-ignored); see its README
├── docs/
│   ├── module1_results_and_limitations.md  # results, interpretation and limitations
│   └── methodology_notes.md                # PAM orientation, coordinate conventions, scope
├── environment.yml / requirements.txt
└── LICENSE
```

## Quick check (no downloads)

The committed result files are enough to re-derive the shortlist (478 → 373 → 2) from the raw Cas-OFFinder output:

```bash
pip install pandas
python scripts/verify_results.py
```

## Reproduce the full analysis

**1. Environment** (Linux / macOS; Cas-OFFinder comes from bioconda)

```bash
conda env create -f environment.yml
conda activate egfr_crispr
python -m ipykernel install --user --name egfr_crispr --display-name "Python (EGFR-CRISPR)"
```

On Windows, or without conda, use `pip install -r requirements.txt` and install [Cas-OFFinder](https://github.com/snugel/cas-offinder) separately so that `cas-offinder` is on your `PATH`.

**2. Run the notebook** from the repository root:

```bash
jupyter lab notebooks/01_EGFR_CRISPR_Guide_Design.ipynb
```

Choose the *Python (EGFR-CRISPR)* kernel and run all cells. The first run downloads about 1 GB of Ensembl files into `data/reference/` (see [`data/reference/README.md`](data/reference/README.md)). If `results/off_target/EGFR_CasOFFinder_results.txt` already exists the Cas-OFFinder search (about 3 min on one CPU for 478 guides) is skipped; delete that file to re-run the search.

All paths are resolved relative to the repository, so no editing is needed.

## Methods in brief

1. Parse *EGFR* transcripts, exons and CDS from the Ensembl GTF; rebuild the canonical CDS from the genome and confirm it matches the Ensembl CDS FASTA (excluding the stop codon).
2. Scan every canonical CDS segment on both strands for NGG PAMs and extract the 20-nt spacer; keep targets lying entirely inside one CDS segment.
3. Re-extract every spacer and PAM from the genome and check sequence, strand, adjacency and coordinates (478 / 478 pass).
4. Compute GC content, longest homopolymer and poly-T flags; compute the share of protein-coding transcripts whose CDS fully contains each 23-nt target.
5. Search all guides genome-wide with Cas-OFFinder (NGG, ≤ 3 mismatches); count hits at each mismatch level; annotate 0- and 1-mismatch sites against the GTF.
6. Apply the filtering criteria above; map the shortlist to exon, CDS and protein coordinates; simulate 1–6 bp deletions.

Details and coordinate conventions: [`docs/methodology_notes.md`](docs/methodology_notes.md).

## Planned extensions

* Run a validated on-target activity model (e.g. Rule Set 3 or DeepHF) on the prepared inputs, recording model versions.
* Off-target search with bulges and non-canonical PAMs (e.g. NAG); account for common human variants.
* Compare guides across clinically relevant *EGFR* isoforms and cell-line expression.
* Unit tests for PAM orientation and coordinate conversion.
* Later modules: EGFR dependency across cancer cell lines, drug-sensitivity associations, compensatory signalling.

## Software

Python 3.11, Biopython, pandas, pyfaidx, matplotlib, Cas-OFFinder. Record the Cas-OFFinder version (printed at the end of the notebook) when reporting results.

## License

MIT, see [`LICENSE`](LICENSE).

**Author:** Rajeshwari
