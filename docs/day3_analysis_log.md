# Day 3 Analysis Log
## Final Scientific Synthesis and Project Closure

### 1. Final Hypothesis Evaluation

The original hypothesis contained two components:

1. Soil-derived *Streptomyces* strains differ in their predicted biosynthetic gene cluster (BGC) repertoires.
2. At least one selected strain contains a predicted BGC without a close match to characterized natural-product clusters in MIBiG.

The first component was supported by the comparative results. Across five genomes, 193 predicted BGC regions representing 33 primary product classes were identified. Eleven classes occurred in only one selected strain, while eight were shared across all five strains. Total BGC region counts ranged from 33 to 47.

The second component could not be established. CompareRiPPson identified peptide-level relationships to MIBiG references in four strains, but these results do not assess complete BGC similarity. KnownClusterBlast results were not detected in the inspected antiSMASH JSON outputs. Consequently, whole-cluster similarity to characterized MIBiG entries remains unresolved.

**Overall hypothesis assessment:** Partially supported. Variation in predicted BGC repertoires was observed, but the presence of a genuinely unmatched or novel biosynthetic cluster was not demonstrated.

The null hypothesis of no variation in predicted BGC repertoires was inconsistent with the observed descriptive differences. However, no inferential statistical testing was performed, and statistical significance cannot be claimed.

### 2. Scope of Interpretation

All findings represent computational predictions and comparative annotations. They do not establish metabolite production, chemical novelty, antimicrobial activity or therapeutic potential.

The five-genome dataset represents an exploratory sample and should not be treated as representative of all soil-derived *Streptomyces* diversity.

### 3. Final Data Visualisation

Five figures were prepared to communicate the comparative results:

1. `bgc_class_heatmap.png` and `.svg` — comparative distribution of 33 primary BGC product classes.
2. `bgc_abundance.png` and `.svg` — total predicted BGC regions across the five genomes.
3. `bgc_class_composition.png` and `.svg` — stacked representation of primary BGC product-class composition.
4. `replicon_bgc_distribution.png` and `.svg` — chromosomal and plasmid-associated BGC distribution.
5. `candidate_bgc_prioritisation.png` and `.svg` — qualitative prioritisation of twelve inspected candidate regions.

All figures were generated using Python and Matplotlib. PNG and SVG versions were retained for report presentation and scalable reproduction.

### 4. Final Project Deliverables

The completed project includes:

- Research protocol and genome metadata.
- Genome QC and antiSMASH summary tables.
- Day 1 and Day 2 analysis logs.
- Final scientific report.
- Comparative BGC analysis scripts.
- Candidate-region summary and prioritisation.
- Five visualisations in PNG and SVG formats.
- Git-based version control and a public GitHub repository.

### 5. Final Project Status

The three-day exploratory comparative genome-mining project was completed computationally.

The observed differences in predicted BGC repertoires support the first component of the research hypothesis. The second component, concerning the absence of close whole-cluster matches to MIBiG, remains unresolved.

The project provides a reproducible computational starting point for subsequent sequence-level comparisons, improved BGC similarity assessment and experimental validation.
