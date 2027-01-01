# Comparative Genome Mining of Soil-Derived *Streptomyces* for Underexplored Antibiotic Biosynthetic Gene Clusters

![Project](https://img.shields.io/badge/Project-Comparative%20Genome%20Mining-blue)
![antiSMASH](https://img.shields.io/badge/antiSMASH-8.0.4-green)
![Python](https://img.shields.io/badge/Python-3.12-blue)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

## Project Overview

This project investigates the biosynthetic gene cluster (BGC) diversity of five soil-derived *Streptomyces* genomes using comparative genome mining.

The objective was to identify differences in predicted biosynthetic repertoires, examine RiPP-related peptide relationships to MIBiG references, and prioritise candidate regions for further investigation.

The study combines antiSMASH-based BGC prediction, custom Python analysis, comparative visualisation and manual inspection of selected genomic regions.

**Important:** This is an exploratory computational study. Predicted BGCs do not establish chemical novelty, metabolite production or antimicrobial activity.

## Research Question

How do the predicted biosynthetic gene cluster repertoires of five selected soil-derived *Streptomyces* strains differ, and which regions warrant further investigation based on their predicted biosynthetic features and available reference comparisons?

## Study Design

| Parameter | Description |
|---|---|
| Organisms | Five soil-derived *Streptomyces* strains |
| Genome assemblies | Complete RefSeq assemblies |
| BGC prediction | antiSMASH 8.0.4 |
| Gene finding | Prodigal |
| Comparative analysis | Custom Python scripts |
| RiPP comparison | CompaRiPPson / MIBiG references |
| Candidate inspection | GenBank region annotations and biosynthetic domains |
| Version control | Git and GitHub |
| Study duration | Three-day computational project |

## Genome Dataset

| Strain | RefSeq accession | Reported soil source |
|---|---|---|
| Sge12 | GCF_002080455.1 | Forest soil of Shengnongjia |
| S8 | GCF_002094995.1 | Soil |
| S465 | GCF_026898115.1 | Soil |
| Qhu-G9 | GCF_027107535.1 | Gobi habitat soil |
| Qhu_M48 | GCF_051305195.1 | Alpine meadow soil |

Both chromosome and plasmid sequence records were included.

## Key Results

### BGC Prediction

**193 predicted BGC regions** were identified across the five genomes.

| Strain | Predicted BGC regions |
|---|---:|
| Sge12 | 41 |
| S8 | 36 |
| S465 | 47 |
| Qhu-G9 | 36 |
| Qhu_M48 | 33 |
| **Total** | **193** |

### Comparative Biosynthetic Diversity

- 33 distinct primary BGC product classes.
- 8 classes shared across all five strains.
- 11 classes detected in only one selected strain.
- 189 chromosome-associated regions.
- 4 plasmid-associated regions.

The most abundant primary product classes were:

| BGC class | Regions |
|---|---:|
| Terpene | 34 |
| T1PKS | 19 |
| NI-siderophore | 14 |
| NRPS | 13 |
| NRPS-like | 12 |
| RiPP-like | 12 |

### Comparative Heatmap

![Comparative BGC class heatmap](figures/bgc_class_heatmap.png)

The heatmap shows the distribution of primary BGC product classes across the five selected genomes.

### BGC Abundance Across Strains

![BGC abundance](figures/bgc_abundance.png)

S465 contained the highest number of predicted BGC regions (47), while Qhu_M48 contained the lowest (33).

### BGC Product-Class Composition

![BGC class composition](figures/bgc_class_composition.png)

This stacked chart illustrates the distribution of primary product classes across the five genomes.

### Chromosomal and Plasmid Distribution

![Replicon BGC distribution](figures/replicon_bgc_distribution.png)

A total of 189 regions were chromosome-associated and four were plasmid-associated.

### Candidate BGC Prioritisation

![Candidate BGC prioritisation](figures/candidate_bgc_prioritisation.png)

Twelve candidate regions were manually inspected and assigned exploratory priority categories: five high, six additional and one low.

### Candidate Prioritisation

Twelve regions underwent detailed inspection.

| Priority | Candidate regions |
|---|---:|
| High | 5 |
| Additional | 6 |
| Low | 1 |

**High-priority candidates:**

| Strain | Region | Predicted biosynthetic features |
|---|---|---|
| Sge12 | region017 | hglE-KS / T1PKS |
| S8 | region022 | RRE-containing / azole-containing-RiPP |
| S8 | region033 | Hybrid transAT-PKS / NRPS / T1PKS / PKS-like |
| S465 | region035 | Crocagin / T1PKS |
| Qhu-G9 | region010 | Phosphoglycolipid / terpene |

These are computationally prioritised regions, not experimentally validated novel antibiotics.

## MIBiG Comparison

CompaRiPPson identified peptide-level relationships to MIBiG references in four strains:

- Sge12, S8 and Qhu_M48: BGC0000553.3, associated with SRO15-2212.
- Qhu-G9: BGC0002120.3, associated with nocathioamide A.
- S465: no MIBiG accession detected in the searched results.

Peptide-level matches do not establish whole-cluster similarity. Whole-BGC comparisons remain unresolved.

## Computational Workflow

1. Select and document genome assemblies.
2. Verify genome metadata and sequence records.
3. Record CDS and protein FASTA statistics.
4. Predict BGC regions using antiSMASH.
5. Extract predicted product-class annotations.
6. Generate a comparative BGC class matrix.
7. Visualise class distributions using a heatmap.
8. Inspect RiPP-related MIBiG peptide comparisons.
9. Manually examine selected candidate regions.
10. Prioritise candidates and evaluate the original hypothesis.

## Repository Structure

```text
soil_streptomyces_bgc/
├── data/
│   ├── raw/
│   └── metadata/
├── docs/
│   ├── research_protocol.md
│   ├── day1_analysis_log.md
│   ├── day2_analysis_log.md
│   ├── day3_analysis_log.md
│   ├── final_project_report.md
│   └── Day1_soil_Streptomyces_genome_mining.Rmd
├── figures/
│   ├── bgc_class_heatmap.png
│   ├── bgc_class_heatmap.svg
│   ├── bgc_abundance.png
│   ├── bgc_abundance.svg
│   ├── bgc_class_composition.png
│   ├── bgc_class_composition.svg
│   ├── replicon_bgc_distribution.png
│   ├── replicon_bgc_distribution.svg
│   ├── candidate_bgc_prioritisation.png
│   └── candidate_bgc_prioritisation.svg
├── results/
│   └── statistics/
├── scripts/
│   ├── compare_bgc_classes.py
│   ├── plot_bgc_heatmap.py
│   ├── create_candidate_summary.py
│   ├── plot_bgc_abundance.py
│   ├── plot_bgc_composition.py
│   ├── plot_replicon_bgc_distribution.py
│   └── plot_candidate_priorities.py
├── .gitignore
└── README.md
```

These scripts generate the comparative BGC matrix, heatmap, candidate summary and four additional scientific visualisations from the existing intermediate statistics files.
Full raw genome downloads and complete antiSMASH result directories are excluded from Git tracking because of their size. The project metadata and analysis summaries are included.

## Reproducibility

### Software

- Ubuntu Linux
- Conda
- Python 3.12.16
- antiSMASH 8.0.4
- Prodigal
- Git

### Re-run comparative analysis

From the repository root:

```bash
python scripts/compare_bgc_classes.py
python scripts/plot_bgc_heatmap.py
python scripts/create_candidate_summary.py
python scripts/plot_bgc_abundance.py
python scripts/plot_bgc_composition.py
python scripts/plot_replicon_bgc_distribution.py
python scripts/plot_candidate_priorities.py
```

These scripts generate the comparative BGC matrix, heatmap and candidate summary from the existing intermediate statistics files.

To reproduce the complete workflow, first obtain the genome sequences and antiSMASH outputs corresponding to the accessions and settings documented in `docs/research_protocol.md`.

## Limitations

- Only five selected genomes were investigated.
- BGC abundance was not normalised by genome size.
- Primary product-class counting used the first `/product=` annotation per region.
- Whole-cluster similarity to MIBiG was not established.
- Several RiPP precursor peptides remain unconfirmed.
- No metabolomic, chemical or antimicrobial activity experiments were conducted.
- Predicted BGCs do not demonstrate expression or production of their associated compounds.

## Conclusion

The five selected soil-derived *Streptomyces* genomes showed variation in their predicted biosynthetic repertoires. The analysis identified 193 predicted BGC regions, 33 primary product classes and twelve candidate regions for further investigation.

The study provides a reproducible computational starting point for comparative natural-product genome mining and subsequent experimental validation.

## References

1. Blin, K. et al. (2025). antiSMASH 8.0. *Nucleic Acids Research*. https://doi.org/10.1093/nar/gkaf334
2. Zdouc, M. et al. (2025). MIBiG 4.0. *Nucleic Acids Research*. https://doi.org/10.1093/nar/gkae1115
3. [antiSMASH CompaRiPPson documentation](https://docs.antismash.secondarymetabolites.org/modules/comparippson/)

---

**Research focus:** Comparative microbial genomics · Genome mining · Biosynthetic gene clusters · RiPPs · Natural-product discovery
