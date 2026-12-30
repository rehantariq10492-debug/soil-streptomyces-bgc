# Day 1 Analysis Log
## Comparative Genome Mining of Soil-Derived Streptomyces

Date: 30 December 2026

## 1. Dataset

Five soil-derived Streptomyces genomes were selected.

| Strain | Accession |
|---|---|
| Sge12 | GCF_002080455.1 |
| S8 | GCF_002094995.1 |
| S465 | GCF_026898115.1 |
| Qhu-G9 | GCF_027107535.1 |
| Qhu_M48 | GCF_051305195.1 |

## 2. Genome Quality Checks

Genome FASTA files were checked against NCBI assembly sizes.
All five genomes contained chromosome and plasmid sequences.

GFF CDS counts and protein FASTA record counts were recorded.
Differences between CDS and protein record counts were retained
for documentation and further interpretation.

Detailed results:
- data/metadata/genome_metadata.csv
- data/metadata/genome_qc_summary.csv

## 3. antiSMASH Analysis

Software: antiSMASH 8.0.4
Gene finding: Prodigal
Taxonomic setting: Bacteria
CPU setting: 2

All five genomes were analysed using the same parameters.

## 4. Predicted BGC Region Counts

| Strain | BGC regions |
|---|---:|
| Sge12 | 41 |
| S8 | 36 |
| S465 | 47 |
| Qhu-G9 | 36 |
| Qhu_M48 | 33 |
| Total | 193 |

Summary:
results/statistics/antismash_summary.csv

## 5. BGC Product Classification

One region-level product annotation was counted per GenBank region
file to avoid counting repeated candidate-cluster and protocluster
annotations.

Classification summaries were saved individually under:
results/statistics/

All five classification totals matched their respective region counts.

## 6. Plasmid-Associated BGC Screening

Plasmid replicons were screened using their accession numbers
in antiSMASH region filenames.

| Strain | Plasmid accession | BGC regions |
|---|---|---:|
| Sge12 | NZ_CP020556.1 | 0 |
| S8 | NZ_CP015446.1 | 0 |
| S465 | NZ_CP114037.1 | 0 |
| Qhu-G9 | NZ_CP114282.1 | 2 |
| Qhu_M48 | NZ_CP195433.1 | 2 |
| Total | | 4 |

Four predicted regions were associated with plasmids.
The remaining 189 regions were associated with chromosomes.

Summary:
results/statistics/plasmid_bgc_summary.csv

## 7. Interpretation and Limitations

BGC predictions indicate biosynthetic potential, not confirmed
metabolite production, chemical novelty or antibiotic activity.

The five-genome dataset supports exploratory comparative analysis.
It does not support broad conclusions about all soil-derived
Streptomyces populations.

## 8. Day 1 Status

- Genome selection and metadata: completed
- Genome download and extraction: completed
- Genome quality checks: completed
- antiSMASH installation and prerequisites: completed
- antiSMASH analysis of five genomes: completed
- BGC region counts: completed
- BGC product classification: completed
- Plasmid-associated BGC screening: completed
