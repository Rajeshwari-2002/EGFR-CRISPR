# Reference data

The reference files are **not** stored in this repository because of their size (the genome alone is
roughly 900 MB compressed, about 3 GB unpacked). The notebook downloads them automatically
(step 2) into this folder; they are excluded from git by `.gitignore`.

| File | Source | Used for |
|---|---|---|
| `Homo_sapiens.GRCh38.dna.primary_assembly.fa.gz` | Ensembl release 115, `fasta/homo_sapiens/dna/` | Guide extraction, validation, Cas-OFFinder search |
| `Homo_sapiens.GRCh38.115.gtf.gz` | Ensembl release 115, `gtf/homo_sapiens/` | Transcript / exon / CDS annotation, off-target annotation |
| `Homo_sapiens.GRCh38.cds.all.fa.gz` | Ensembl release 115, `fasta/homo_sapiens/cds/` | Validation of the reconstructed canonical CDS; deletion simulation |
| `Homo_sapiens.GRCh38.pep.all.fa.gz` | Ensembl release 115, `fasta/homo_sapiens/pep/` | Protein sequence check |

Base URL: `https://ftp.ensembl.org/pub/release-115/`

The notebook also creates, locally:

* `Homo_sapiens.GRCh38.dna.primary_assembly.fa` (+ `.fai` index): the decompressed genome
* `cas_offinder_GRCh38/`: a folder containing a link to that FASTA, which is what Cas-OFFinder reads

All four downloads must come from the **same Ensembl release** and the genome / GTF must use the same
chromosome naming (Ensembl style: `7`, not `chr7`). To use a different release, change
`ENSEMBL_RELEASE` in the first code cell of the notebook, and expect coordinates to be re-checked.
