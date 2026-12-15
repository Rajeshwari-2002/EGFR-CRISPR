# Computational EGFR CRISPR Guide Design and Knockout Assessment

## Project overview

This project presents a computational workflow for designing and prioritising CRISPR-Cas9 guide RNAs targeting the human **Epidermal Growth Factor Receptor (EGFR)** gene.

This study combines reference-genome-based guide design, sequence validation, transcript conservation analysis, genome-wide off-target screening and hypothetical editing outcome simulation to identify candidate guides for further investigation of EGFR disruption.

**Project type:** Computational Bioinformatics  
**Genome assembly:** GRCh38  
**Annotation:** Ensembl release 115  
**Primary tools:** Python, Biopython, pandas, pyfaidx, Cas-OFFinder and Matplotlib.

## Research objective

To identify candidate SpCas9 guide RNAs targeting the EGFR coding sequence and evaluate their sequence characteristics, predicted genomic specificity, transcript coverage and potential protein-level consequences of hypothetical editing events.

## Module 1 – EGFR CRISPR guide design and computational knockout assessment

### Workflow

1. Download and prepare the GRCh38 reference genome and Ensembl annotation.
2. Identify the canonical EGFR transcript and coding sequence.
3. Generate candidate 20-nucleotide SpCas9 guide RNAs with NGG PAMs.
4. Validate guide sequences, PAM orientation and genomic coordinates.
5. Evaluate GC content, homopolymer features and protein-coding transcript coverage.
6. Perform genome-wide off-target screening using Cas-OFFinder.
7. Annotate selected potential off-target sites using Ensembl GTF annotation.
8. Prioritise candidate guides using sequence-quality and specificity criteria.
9. Map shortlisted guides to EGFR exon and protein coordinates.
10. Simulate hypothetical deletion events and assess reading-frame changes and premature stop codons.

### Key results

- **478** candidate guide RNAs generated.
- **373** candidates retained after preliminary filtering.
- **2** candidates retained after stringent prioritisation.
- Both shortlisted candidates have 50% GC content.
- Both cover 9 of 11 annotated protein-coding EGFR transcripts (81.82%).
- Neither shortlisted guide had additional genomic matches with one, two or three mismatches in the performed Cas-OFFinder search.
- An additional exact match within the ERBB3 coding region was identified for EGFR_gRNA_0351, which was excluded from the final shortlist.
- Hypothetical frameshift deletions produced premature stop codons in the simulated translations.

### Final shortlisted guide RNAs

| Guide ID | Guide sequence (5'–3') | PAM | GC content | Transcript coverage |
|---|---|---|---:|---:|
| EGFR_gRNA_0153 | TCCTGCCGCGTATGATTTCT | AGG | 50% | 81.82% |
| EGFR_gRNA_0155 | ACCTAGAAATCATACGCGGC | AGG | 50% | 81.82% |

Both guides target overlapping regions within EGFR exon 11. Their predicted cleavage boundaries are 10 bp apart.

### Hypothetical editing outcome analysis

Deletions of 1, 2, 4 and 5 bp produced simulated frameshifts and premature termination. Deletions of 3 and 6 bp preserved the reading frame in the tested scenarios.

These results illustrate possible consequences of different editing outcomes; they do not represent experimentally measured NHEJ repair frequencies.

## Repository structure

- `notebooks/` – Main computational analysis (`01_EGFR_CRISPR_Guide_Design.ipynb`).
- `scripts/` – `verify_results.py` (re-derives the headline numbers from the saved results) and `make_figure.py`.
- `results/tables/` – Candidate, quality-control, transcript-coverage, off-target-annotation and final shortlist tables.
- `results/off_target/` – Cas-OFFinder input and raw output.
- `results/figures/` – Visualisations.
- `data/reference/` – Reference-data documentation; the downloaded files themselves are git-ignored.
- `docs/` – Results, interpretation, limitations and methodology notes.

## Software and reproducibility

The analysis was performed using Python and command-line bioinformatics tools.

See `environment.yml` (conda) or `requirements.txt` (pip) for the Python dependencies. Cas-OFFinder is an additional command-line dependency; its version is printed at the end of the notebook and should be recorded with any reported results.

The reference genome and Ensembl annotation files are not included because of their size. Their sources, versions and expected filenames are documented in `data/reference/README.md`. The notebook downloads them automatically.

`python scripts/verify_results.py` re-derives the 478 → 373 → 2 shortlist from the committed result files without any reference data.

## Scientific interpretation and limitations

The shortlisted guides are computationally prioritised candidates, not experimentally validated CRISPR reagents.

- Cas-OFFinder matches represent predicted sequence matches, not confirmed cleavage events.
- The off-target search used the selected reference genome, NGG PAM model and up to three mismatches.
- Transcript coverage reflects annotated protein-coding transcripts, not measured expression in a particular cell line.
- GC content and sequence-quality filters do not establish guide activity.
- Validated RuleSet3 or DeepHF activity scores were not obtained.
- Deletion simulations are hypothetical and do not predict actual repair frequencies.
- No experimental editing, RNA/protein measurement or functional validation was performed.

## Conclusion

The computational workflow prioritised EGFR_gRNA_0153 and EGFR_gRNA_0155 as promising candidates for further investigation of EGFR disruption. Both displayed favourable sequence characteristics and preliminary specificity under the applied screening criteria. Hypothetical frameshift outcomes suggested the potential for premature EGFR protein termination.

Experimental validation will be required to establish guide activity, editing efficiency, repair outcomes and functional knockout.

## Future work

Subsequent project modules will investigate:

- EGFR dependency across cancer cell lines.
- Drug sensitivity and pharmacogenomic associations.
- Compensatory signalling and potential resistance mechanisms.
- Candidate alternative therapeutic targets.

---

**Author:** Rajeshwari  
**Project:** Computational EGFR CRISPR Investigation