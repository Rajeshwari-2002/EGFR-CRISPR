# EGFR-CRISPR

**Computational Design and Genome-Wide Specificity Assessment of CRISPR-Cas9 Guide RNAs Targeting EGFR**

## Research question

Can candidate SpCas9 guide RNAs targeting the human EGFR coding sequence be identified computationally and assessed for sequence properties and potential genome-wide off-target matches?

## Scope

- Human GRCh38 reference assembly
- EGFR (`ENSG00000146648`)
- SpCas9 canonical PAM: NGG
- 20-nt guide spacer
- CDS-targeting guide discovery for a selected transcript
- Cas-OFFinder input generation and optional output parsing

## Important interpretation limits

This repository's Python pipeline identifies candidate guides and calculates transparent sequence descriptors such as GC percentage and homopolymer length. These descriptors are **not** validated on-target activity predictions. A validated activity model (for example, an appropriately versioned Doench/Rule Set implementation) should be added and documented separately before making claims about predicted editing efficiency.

Cas-OFFinder matches are potential off-target sequence matches, not proof of cleavage. Computational results require experimental validation.

## 1. Set up

```bash
conda env create -f environment.yml
conda activate egfr_crispr
python -m ipykernel install --user --name egfr_crispr --display-name "Python (EGFR-CRISPR)"
```

## 2. Add reference files

Place the following files in `data/`:

- `GRCh38.primary_assembly.genome.fa`
- `Homo_sapiens.GRCh38.112.gtf` (or a matching GRCh38 Ensembl GTF)

The FASTA and GTF must use the same genome assembly and compatible chromosome naming. If your files have different names, update `config.json`.

The example GTF filename is Ensembl release 112. You may use another release, but record the release and keep the FASTA/GTF assembly consistent.

## 3. Run guide discovery

From the repository root:

```bash
python scripts/egfr_crispr_pipeline.py --config config.json
```

Outputs:
- `results/EGFR_gene_metadata.csv`
- `results/EGFR_candidate_gRNAs.csv`
- `results/cas_offinder_input.txt`

By default, the pipeline selects the transcript with the longest annotated CDS. This is a transparent fallback, not a biological claim that it is the only relevant EGFR transcript. Review the transcript and, where appropriate, specify a transcript ID in `config.json`.

## 4. Genome-wide off-target search

Install Cas-OFFinder using its official documentation and make its executable available on PATH. Confirm the syntax for your installed build.

The pipeline writes `results/cas_offinder_input.txt`. It contains the reference FASTA path, output mode, mismatch pattern and one guide query per candidate. The query PAM is represented as `AGG` because the pattern uses `N` at the first PAM position and `GG` at the final two positions.

Run:

```bash
cas-offinder results/cas_offinder_input.txt G results/offtargets_raw.txt
```

Then parse the output:

```bash
python scripts/egfr_crispr_pipeline.py --config config.json --parse-offtargets
```

Check the Cas-OFFinder output column format against the documentation for your installed version. The parser preserves each raw line to support auditing.

## 5. Notebook

Open `notebooks/01_run_pipeline.ipynb` in JupyterLab and select the `Python (EGFR-CRISPR)` kernel.

## 6. Next analysis modules

Before publication-quality interpretation, extend the project with:
1. Transcript-aware exon/CDS comparison across clinically relevant EGFR isoforms.
2. A validated on-target activity prediction implementation, with model/version and citation.
3. Off-target annotation against the same GRCh38 GTF (including intronic, exonic, promoter and intergenic context).
4. A per-guide summary of mismatch counts and mismatch positions.
5. A transparent ranking strategy that reports each metric separately.
6. Unit tests for PAM orientation, guide sequence and coordinate conventions.

## Citation and reproducibility

Record the exact Ensembl release, FASTA source, Cas-OFFinder version, mismatch threshold, transcript ID, and software environment used for each run.
