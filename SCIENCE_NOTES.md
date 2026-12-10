# Scientific notes and coordinate conventions

## PAM orientation

SpCas9's canonical PAM is 5'-NGG-3' when read on the PAM-containing strand.

When scanning the forward-reference genome:
- A plus-oriented PAM appears as `NGG`; its spacer is the 20 bases immediately upstream on the forward reference.
- A minus-oriented PAM appears as `CCN` on the forward reference; its spacer is the 20 bases immediately downstream, reverse-complemented into guide 5'->3' orientation.

The pipeline stores guide sequences as DNA alphabet (T rather than U), written 5'->3'.

## Coordinate conventions

GTF coordinates are 1-based inclusive. Python string slices are 0-based half-open. The pipeline converts the gene interval to a Python slice and reports spacer/PAM coordinates in 1-based inclusive forward-reference coordinates.

## Transcript selection

The default is the transcript with the longest annotated CDS among transcripts with CDS records in the supplied GTF. This is a computational default only. For a real biological question, inspect transcript expression, protein-coding status, clinically relevant isoforms, and whether the intended edit should affect all or only selected isoforms.

## Scope limitations

This starter pipeline filters guides whose entire spacer lies within a CDS segment of the selected transcript. It does not yet guarantee that a guide has no common human variants, no problematic sequence motifs, suitable chromatin accessibility, or acceptable activity in a particular cell type.

GC percentage and homopolymer length are descriptors, not a substitute for validated activity scoring. Potential off-target matches require annotation and experimental validation.
