# Methodology notes and coordinate conventions

## PAM orientation

SpCas9's canonical PAM is 5'-NGG-3', read on the strand that carries the guide sequence.

When scanning the forward reference sequence:

* **PAM on the forward strand:** appears as `NGG`. The spacer is the 20 bases immediately upstream (to the left).
* **PAM on the reverse strand:** appears as `CCN` on the forward reference. The spacer is the 20 bases immediately downstream (to the right), reverse-complemented to give the guide 5'→3'.

In the result tables `pam_strand` is the strand carrying the NGG PAM (the strand whose sequence equals the guide). `target_strand` is the opposite strand, which the guide base-pairs with. Guide sequences are stored in the DNA alphabet (T, not U), 5'→3'.

## Coordinate conventions

| Source | Convention |
|---|---|
| GTF (Ensembl) | 1-based, inclusive |
| pyfaidx slicing (`genome["7"][a:b]`) | 0-based, half-open, so a 1-based inclusive interval `[s, e]` is `[s - 1 : e]` |
| Cas-OFFinder `position` column | 0-based start of the 23-mer on the forward strand, so the 1-based interval is `[position + 1, position + 23]` |
| Result tables (`spacer_start`, `pam_end`, ...) | 1-based, inclusive, forward-strand coordinates |

The notebook checks the Cas-OFFinder convention by re-extracting a sample of hit sequences from the genome (step 10).

## Cut site

SpCas9 cuts 3 bp from the PAM, between positions 17 and 18 of the spacer. `predicted_cut_genomic` is the last forward-strand base before the cut, for both strands:

* PAM strand `+`: `pam_start - 4`
* PAM strand `-`: `pam_end + 3`

The cut is mapped to the canonical CDS (EGFR is on the plus strand, so CDS order equals genomic order) and then to an amino acid with `(cds_position - 1) // 3 + 1`.

**Protein numbering:** amino acids are numbered on the Ensembl canonical protein from the initiator methionine (1,210 aa, signal peptide included). This is the numbering used for clinical variants such as L858R and T790M. Some structural papers instead use mature-protein numbering, which is 24 residues lower (for example T766M for T790M); convert before comparing positions across sources.

## Transcript selection

The analysis uses the **Ensembl canonical transcript `ENST00000275493`**, set explicitly in the notebook. It is a defined reference choice, not a statement that this is the only relevant *EGFR* isoform. Transcript coverage (the share of the 11 annotated protein-coding transcripts whose CDS fully contains a guide's 23-nt target) is reported separately so that isoform-specific effects are visible.

## What the guide search does and does not cover

* Only targets lying **entirely within a single canonical CDS segment** are considered. Guides spanning an exon-exon junction, and guides in UTRs or introns, are not examined.
* The off-target search uses the reference genome, NGG PAMs, up to 3 mismatches and no DNA/RNA bulges. Non-canonical PAMs (such as NAG) and common human variants are not considered.
* Off-target annotation is coarse (`gene`, `exon`, `CDS` overlap): UTR is not distinguished from intron, and regulatory regions are not examined.
* GC content, homopolymer length and poly-T are descriptors, not validated activity scores. Chromatin accessibility and cell-type effects are not modelled.

## Filtering criteria for the shortlist

1. Exactly one exact genomic match (the intended site) and no 1-mismatch hit.
2. GC content 40–70 %.
3. Targets at least 9 of 11 protein-coding transcripts (≥ 81.82 %).
4. No 2- or 3-mismatch hit.
5. No homopolymer of 4 or more identical bases and no `TTTT`.

All metrics are kept as separate columns in `results/tables/` so alternative thresholds can be applied.
