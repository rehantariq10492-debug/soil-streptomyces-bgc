# Comparative Genome Mining of Soil-Derived *Streptomyces* for Underexplored Antibiotic Biosynthetic Gene Clusters

## Abstract

Soil-derived *Streptomyces* are important sources of specialized metabolites and potential antibiotic-producing biosynthetic pathways. This exploratory computational study compared the biosynthetic gene cluster (BGC) repertoires of five soil-derived *Streptomyces* genomes to identify differences in predicted biosynthetic diversity and prioritise regions for further investigation.

Five complete genome assemblies were selected using documented soil isolation sources. The genomes were analysed using antiSMASH 8.0.4 with bacterial taxonomic settings and Prodigal gene finding. Predicted BGC product classes were extracted and compared using custom Python scripts. RiPP-related peptide comparisons against MIBiG references were also examined, followed by manual inspection of selected candidate regions.

Across the five genomes, 193 predicted BGC regions representing 33 primary product classes were identified. Eight classes were shared across all five strains, while eleven occurred in only one selected strain. Four BGC regions were associated with plasmids. Twelve candidate regions underwent detailed inspection, resulting in five high-priority, six additional-priority and one lower-priority candidates.

The findings demonstrate variation in predicted biosynthetic repertoires among the selected genomes. However, whole-cluster novelty, metabolite production and antimicrobial activity were not established. The results provide a preliminary computational shortlist for future experimental and comparative investigation.

## 1. Introduction

Microbial natural products are important sources of bioactive compounds and drug leads. Members of the genus *Streptomyces* possess diverse biosynthetic pathways, including non-ribosomal peptide synthetase (NRPS), polyketide synthase (PKS), and ribosomally synthesised and post-translationally modified peptide (RiPP) systems.

Genome mining enables the identification of predicted biosynthetic gene clusters directly from genome sequences. antiSMASH is a widely used platform for detecting and annotating such regions, including predicted biosynthetic classes and associated domain architectures [1].

The presence of a predicted BGC does not demonstrate that its product is expressed, chemically novel or biologically active. Comparative analysis and careful candidate prioritisation are therefore necessary steps before experimental validation.

This study investigates predicted BGC diversity in five selected soil-derived *Streptomyces* genomes and identifies candidate regions that warrant further examination.

## 2. Research Question and Hypothesis

### 2.1 Research question

How do the predicted biosynthetic gene cluster repertoires of five selected soil-derived *Streptomyces* strains differ, and which regions warrant further investigation based on their predicted biosynthetic features and available reference comparisons?

### 2.2 Hypothesis

Soil-derived *Streptomyces* strains differ in their BGC repertoires, and at least one selected strain contains a predicted BGC without a close match to characterized natural-product clusters in MIBiG.

### 2.3 Null hypothesis

The selected strains do not show meaningful differences in their predicted BGC repertoires, and none contains a predicted BGC without a close match to characterized natural-product clusters under the comparison criteria.

## 3. Materials and Methods

### 3.1 Genome selection

Five complete *Streptomyces* genome assemblies were selected based on their documented soil isolation sources and availability of chromosome and plasmid sequence records.

| Strain | RefSeq accession | BioProject | BioSample | Reported isolation source |
|---|---|---|---|---|
| Sge12 | GCF_002080455.1 | PRJNA380743 | SAMN06647473 | Forest soil of Shengnongjia |
| S8 | GCF_002094995.1 | PRJNA318942 | SAMN04870419 | Soil |
| S465 | GCF_026898115.1 | PRJNA881791 | SAMN30915918 | Soil |
| Qhu-G9 | GCF_027107535.1 | PRJNA911029 | SAMN32157179 | Gobi habitat soil |
| Qhu_M48 | GCF_051305195.1 | PRJNA1272036 | SAMN48892125 | Alpine meadow soil |

Both chromosome and plasmid records were retained for genome mining.

### 3.2 Genome quality and annotation checks

Genome metadata, assembly sizes, annotated coding sequences and protein FASTA record counts were recorded.

The difference between annotated CDS counts and protein FASTA records was retained as a descriptive QC measure. These differences were not assumed to represent pseudogenes or failed predictions.

### 3.3 BGC prediction

BGC prediction was performed using antiSMASH version 8.0.4.

The following settings were applied consistently:

- Taxonomic setting: bacteria
- Gene-finding tool: Prodigal
- CPU allocation: 2

All five genome analyses completed successfully.

Predicted BGC regions were counted from antiSMASH outputs. Product-class counts were extracted from region annotations. For the primary comparative matrix, only the first `/product=` annotation per region was counted. Consequently, a region with multiple predicted products contributed one primary product category to the matrix.

### 3.4 Comparative BGC analysis

A custom Python script, `scripts/compare_bgc_classes.py`, was used to generate a comparative matrix of primary BGC product classes across the five strains.

The analysis included:

- Total predicted BGC regions per strain.
- Number of distinct primary product classes.
- Classes shared by all five strains.
- Classes occurring in only one selected strain.
- Overall distribution of primary product classes.

A heatmap was generated using `scripts/plot_bgc_heatmap.py`.

### 3.5 MIBiG and RiPP-related comparisons

RiPP-related peptide comparisons reported by the antiSMASH CompaRiPPson module were examined using the available JSON outputs.

Detected MIBiG accessions, reference compound annotations, query genes and extracted peptide match counts were recorded.

CompaRiPPson comparisons concern precursor peptide sequence relationships. They do not independently establish whole-BGC similarity. The extracted match counts were treated as peptide-level observations rather than percentages of complete cluster identity.

MIBiG provides curated reference information for experimentally characterised biosynthetic gene clusters [2].

No KnownClusterBlast entries were detected in the inspected antiSMASH JSON outputs. Therefore, complete BGC similarity to known reference clusters remained unresolved.

### 3.6 Candidate-region inspection and prioritisation

Twelve selected antiSMASH regions were inspected at the GenBank annotation level.

The assessment considered:

1. Strain-specific primary product classes within the selected dataset.
2. Predicted biosynthetic products and cluster architecture.
3. Core biosynthetic domains and their reported significance.
4. Nearby biosynthetic, regulatory and transport-associated genes.
5. Available RiPP peptide-level MIBiG comparisons.
6. Region boundaries, contig-edge status and other limitations.

Candidates were assigned exploratory priorities:

- **High:** comparatively strong region-level evidence and/or distinctive biosynthetic architecture.
- **Additional:** interesting predicted features requiring further confirmation.
- **Low:** weaker or less specific evidence.

These categories represent qualitative computational prioritisation, not experimentally validated probabilities of discovering new compounds.

### 3.7 Computational environment and reproducibility

The project was conducted in an Ubuntu environment using Conda.

Principal software and analysis components included:

- antiSMASH 8.0.4
- Prodigal gene finding
- Python 3.12.16
- Custom Python scripts
- Git and GitHub for version control

Important analysis outputs, scripts, metadata, figures and logs were organised within the project repository. Large raw genome downloads and full antiSMASH output directories were excluded from Git tracking.

## 4. Results

### 4.1 Genome characteristics and QC

The five selected assemblies ranged from approximately 7.60 to 9.90 Mb.

| Strain | Genome size (bp) | GFF CDS count | Protein records |
|---|---:|---:|---:|
| Sge12 | 8,110,698 | 7,228 | 7,112 |
| S8 | 7,601,864 | 6,479 | 6,330 |
| S465 | 9,662,200 | 7,944 | 7,696 |
| Qhu-G9 | 9,899,183 | 8,753 | 8,407 |
| Qhu_M48 | 8,281,248 | 7,365 | 7,044 |

The assemblies included chromosome and plasmid records. Differences between CDS and protein record counts ranged from 116 to 346. These discrepancies were recorded but not independently resolved.

### 4.2 Overall BGC abundance

antiSMASH predicted 193 BGC regions across the five genomes.

| Strain | Predicted BGC regions |
|---|---:|
| Sge12 | 41 |
| S8 | 36 |
| S465 | 47 |
| Qhu-G9 | 36 |
| Qhu_M48 | 33 |
| **Total** | **193** |

S465 contained the largest number of predicted regions (47), while Qhu_M48 contained the smallest number (33).

These values represent raw predicted region counts and were not normalised for genome size.

### 4.3 Chromosomal and plasmid-associated regions

A total of 189 regions were associated with chromosomes and four with plasmids.

| Strain | Chromosomal regions | Plasmid-associated regions |
|---|---:|---:|
| Sge12 | 41 | 0 |
| S8 | 36 | 0 |
| S465 | 47 | 0 |
| Qhu-G9 | 34 | 2 |
| Qhu_M48 | 31 | 2 |
| **Total** | **189** | **4** |

The four plasmid-associated regions occurred in Qhu-G9 and Qhu_M48. Their plasmid location is an interesting genomic feature, but it does not independently establish horizontal gene transfer.

### 4.4 Comparative BGC product-class diversity

The primary product-class matrix contained 33 distinct classes across the five strains.

Eight classes were shared by all five:

- NI-siderophore
- NRPS
- RiPP-like
- T1PKS
- T3PKS
- Ectoine
- Terpene
- Terpene-precursor

Eleven classes occurred in only one selected strain:

| Strain | Dataset-specific classes |
|---|---|
| Sge12 | CDPS, hglE-KS, lanthipeptide-class-IV |
| S8 | RRE-containing, transAT-PKS |
| S465 | Crocagin, hserlactone, oligosaccharide |
| Qhu-G9 | lanthipeptide-class-I, phosphoglycolipid |
| Qhu_M48 | linaridin |

The most abundant primary product classes were:

| BGC class | Number of regions |
|---|---:|
| Terpene | 34 |
| T1PKS | 19 |
| NI-siderophore | 14 |
| NRPS | 13 |
| NRPS-like | 12 |
| RiPP-like | 12 |
| Terpene-precursor | 11 |
| Ectoine | 9 |

Terpene regions were the most abundant class overall. Qhu_M48 had the highest terpene count (9), while S465 had the highest T1PKS count (9).

These counts describe the first product annotation per region, not every secondary product annotation in multi-product regions.

### 4.5 RiPP-related MIBiG comparisons

CompaRiPPson results identified peptide-level relationships to MIBiG references in four strains.

| Strain | Query gene | MIBiG accession | Reference compound | Extracted match count |
|---|---|---|---|---:|
| Sge12 | ctg1_697 | BGC0000553.3 | SRO15-2212 | 11 |
| S8 | ctg1_1986 | BGC0000553.3 | SRO15-2212 | 21 |
| S465 | — | No accession detected | — | — |
| Qhu-G9 | ctg1_5557 | BGC0002120.3 | Nocathioamide A | 5 |
| Qhu_M48 | ctg1_2666 | BGC0000553.3 | SRO15-2212 | 12 |

Three strains showed a peptide-level relationship to BGC0000553.3, while Qhu-G9 showed a relationship to BGC0002120.3.

S8 had the highest extracted match count for BGC0000553.3. These values are not whole-cluster identity percentages.

S465 had no accession detected in the searched CompaRiPPson results. This does not establish that its predicted clusters lack related reference sequences.

Importantly, the detected peptide matches were not assigned to the manually inspected candidate regions unless a direct locus-level connection was established. The reported matches therefore remain separate from the candidate-region assessments.

### 4.6 Candidate-region assessment

Twelve regions were selected for detailed inspection.

| Strain | Region | Predicted products | Priority |
|---|---|---|---|
| Sge12 | region006 | CDPS | Additional |
| Sge12 | region014 | Lanthipeptide-class-IV | Additional |
| Sge12 | region017 | hglE-KS; T1PKS | High |
| S8 | region022 | RRE-containing; azole-containing-RiPP | High |
| S8 | region026 | RRE-containing | Additional |
| S8 | region033 | transAT-PKS; NRPS; T1PKS; PKS-like | High |
| S465 | region006 | hserlactone | Low |
| S465 | region022 | Oligosaccharide | Additional |
| S465 | region035 | Crocagin; T1PKS | High |
| Qhu-G9 | region002 | Lanthipeptide-class-I | Additional |
| Qhu-G9 | region010 | Phosphoglycolipid; terpene | High |
| Qhu_M48 | region002 | Linaridin; NRPS-like; NRPS | Additional |

#### High-priority candidates

**Sge12 region017 — hglE-KS/T1PKS**

This region contains interleaved hglE-KS and T1PKS protocluster predictions, with supporting HglE, PKS ketosynthase and acyltransferase domain annotations. Its complex polyketide-associated architecture warrants further investigation. The exact product and relationship between the protoclusters remain unresolved.

**S8 region022 — RRE-containing/azole-containing-RiPP**

The region contains RiPP-associated recognition and modification signatures, including RRE-associated, YcaO and lantipeptide-associated domains. The antiSMASH annotation groups separate protoclusters as neighbouring predictions. A precursor peptide and final product have not been confirmed.

**S8 region033 — hybrid PKS/NRPS region**

This large chemical-hybrid candidate contains transAT-PKS, NRPS, T1PKS and PKS-like protocluster predictions. The large synthase encoded by ctg1_6231 contains both NRPS and PKS-related domains, providing strong architectural evidence for a complex hybrid biosynthetic system. The four protoclusters are grouped within one candidate cluster; they should not be interpreted as four independent BGC regions.

**S465 region035 — Crocagin/T1PKS**

This region contains Crocagin and T1PKS predictions. The Crocagin-associated PhyH and Carbam_trans_N domains support the product-class prediction, while a separate T1PKS protocluster is grouped in a neighbouring candidate annotation. The predicted product and biological activity remain unconfirmed.

**Qhu-G9 region010 — phosphoglycolipid/terpene**

The region contains phosphoglycolipid and terpene protocluster predictions, supported by MoeO5, MoeGT and T2TS domain annotations. The protoclusters are annotated as interleaved within one candidate cluster. Their functional relationship and final products require further investigation.

#### Additional-priority candidates

Sge12 region014 contains a lanthipeptide-class-IV prediction supported by LANC-like and kinase-related domains. A nearby short ORF may warrant precursor-peptide investigation, but its role is not confirmed.

Sge12 region006 contains a CDPS core gene with strong domain support. The functional relationships of neighbouring genes remain unresolved.

S8 region026 contains RRE-related profiles, including PqqD_RRE and Stand_Alone_Lasso_RRE annotations on the same gene. Its broad detection rule does not establish a specific RiPP family.

S465 region022 contains glycosyltransferase and MGT-related domain evidence supporting an oligosaccharide prediction. The broad region also contains transposase and phage-integrase annotations.

Qhu-G9 plasmid region002 contains LanC-like and Lant_dehydr_C core biosynthetic domains supporting a lanthipeptide-class-I prediction. Its plasmid location is notable, but a precursor peptide and horizontal transfer event were not established.

Qhu_M48 plasmid region002 contains a CypI-associated linaridin prediction. The overall region also includes NRPS-like and NRPS protocluster predictions and is associated with a contig edge. The precursor peptide and completeness of the broader region remain unresolved.

#### Lower-priority candidate

S465 region006 contains an hserlactone prediction based on an Autoind_synth domain with a relatively weak reported score. The region warrants lower priority until stronger sequence-level or functional evidence is available.

### 4.7 Candidate-priority summary

| Priority | Number of regions |
|---|---:|
| High | 5 |
| Additional | 6 |
| Low | 1 |
| **Total** | **12** |

The ranking is a qualitative assessment based on available computational evidence. It does not represent confirmed novelty or biological activity.

### 4.8 Data Visualisation

Five figures were generated to summarise the comparative BGC analysis and candidate prioritisation.

**Figure 1. Comparative BGC class distribution.**

![Comparative BGC class heatmap](../figures/bgc_class_heatmap.png)

Heatmap showing the distribution of 33 primary BGC product classes across the five selected *Streptomyces* genomes. Cell values indicate the number of regions assigned to each primary product class.

**Figure 2. Predicted BGC abundance across strains.**

![BGC abundance](../figures/bgc_abundance.png)

Horizontal bar chart comparing the total predicted BGC regions in each genome. S465 had the highest count (47), while Qhu_M48 had the lowest (33).

**Figure 3. Primary BGC product-class composition.**

![BGC class composition](../figures/bgc_class_composition.png)

Stacked bar chart illustrating the primary product-class composition of the five genomes. Each region contributes only its first `/product=` annotation to this comparison.

**Figure 4. Chromosomal and plasmid-associated BGC distribution.**

![Replicon distribution](../figures/replicon_bgc_distribution.png)

Stacked bar chart showing the genomic replicon distribution of predicted BGC regions. A total of 189 regions were chromosome-associated and four were plasmid-associated.

**Figure 5. Candidate BGC prioritisation.**

![Candidate BGC prioritisation](../figures/candidate_bgc_prioritisation.png)

Visualisation of the twelve manually inspected candidate regions according to their exploratory priority classifications: five high-priority, six additional-priority and one low-priority candidate.

All figures were generated using Python and Matplotlib. PNG files are provided for report display, with corresponding SVG files retained as vector graphics for scalable reproduction.

## 5. Discussion

### 5.1 Variation in predicted biosynthetic repertoires

The five selected genomes showed differences in predicted BGC abundance and product-class composition. The observation of 33 primary product classes, including eleven classes found in only one selected strain, indicates substantial variation within this small dataset.

The shared classes suggest that some biosynthetic capacities are widespread among the selected genomes, whereas the strain-specific annotations identify regions that may warrant closer comparison.

These observations are descriptive. The sample size and selection strategy do not support generalisation to all soil-derived *Streptomyces*.

### 5.2 RiPP reference relationships

CompaRiPPson identified peptide-level relationships to MIBiG references in four strains. The recurring SRO15-2212-associated reference in three strains and the distinct nocathioamide A-associated reference in Qhu-G9 indicate different peptide-level relationships across the selected genomes.

However, precursor peptide similarity alone cannot establish conservation of the surrounding biosynthetic machinery or chemical identity of the final product.

### 5.3 Candidate interpretation

The selected high-priority regions contain distinctive predicted biosynthetic architectures or supporting core-domain evidence. The hybrid PKS/NRPS region in S8, Crocagin-associated region in S465 and phosphoglycolipid/terpene region in Qhu-G9 are particularly interesting targets for additional sequence-level analysis.

The RiPP-associated candidates also merit further work, particularly where precursor peptide identification remains uncertain.

The candidate ranking should be interpreted as a starting point for more detailed comparative and experimental investigation, rather than a declaration of newly discovered antibiotics.

## 6. Limitations

1. Only five selected genome assemblies were analysed.
2. The genome sample was exploratory and not designed to represent all soil-derived *Streptomyces* diversity.
3. Raw BGC counts were not normalised for genome size.
4. The primary product-class matrix counted only the first `/product=` annotation per region.
5. CDS and protein FASTA record counts differed, and the causes were not independently resolved.
6. CompaRiPPson peptide-level comparisons do not establish complete BGC similarity.
7. KnownClusterBlast results were not detected in the inspected JSON outputs; whole-cluster comparison against known clusters therefore remains unresolved.
8. Precursor peptides were not confirmed for several RiPP-associated candidates.
9. Predicted product classes and domain annotations do not prove metabolite production.
10. No metabolomic, chemical, structural or antimicrobial activity experiments were conducted.
11. Some candidate regions contain interleaved or neighbouring protoclusters, and these annotations do not prove that all predicted components form one functional pathway.
12. The Qhu_M48 linaridin-associated region is contig-edge associated, limiting interpretation of its full genomic context.

## 7. Future Directions

The following steps would strengthen the analysis:

1. Inspect antiSMASH HTML reports and execution settings to clarify the availability of known-cluster comparisons.
2. Perform explicit whole-cluster similarity comparisons against a current MIBiG reference release.
3. Investigate candidate RiPP precursor peptides using specialised precursor-recognition approaches and manual genomic-context analysis.
4. Examine the boundaries, gene content and architecture of the highest-priority candidates in greater detail.
5. Conduct comparative analyses across a larger and more systematically selected set of soil-derived *Streptomyces* genomes.
6. Consider phylogenomic and BGC-family analyses to distinguish strain-specific patterns from broader evolutionary relationships.
7. If experimental resources become available, investigate candidate expression and metabolite production using suitable culture conditions and analytical chemistry.
8. Test promising extracts or purified compounds for antimicrobial activity only after appropriate experimental validation.

## 8. Final Hypothesis Evaluation

The first component of the original hypothesis was supported: the five selected genomes showed differences in their predicted BGC repertoires, including variation in region counts and primary product classes.

The second component could not be established. Although CompaRiPPson detected peptide-level MIBiG relationships in four strains, complete BGC similarity was not assessed sufficiently to demonstrate that any candidate lacked a close known-cluster match.

**Overall assessment: partially supported.**

The null hypothesis of no variation in predicted BGC repertoires was inconsistent with the observed descriptive differences. However, no inferential statistical testing was performed, and statistical significance cannot be claimed.

## 9. Conclusion

This exploratory comparative genome-mining study identified 193 predicted BGC regions across five soil-derived *Streptomyces* genomes, representing 33 primary product classes. Eight classes were shared across all five strains, while eleven were found in only one selected strain. Four predicted regions were associated with plasmids.

Detailed inspection of twelve candidate regions identified five high-priority targets, six additional-priority regions and one lower-priority region. These candidates display a range of predicted biosynthetic architectures, including hybrid PKS/NRPS systems, RiPP-associated pathways, Crocagin-associated features and phosphoglycolipid/terpene predictions.

The results support variation in predicted biosynthetic repertoires within the selected dataset and provide a structured shortlist for further investigation. They do not establish the discovery of novel compounds, antibiotic production or antimicrobial activity.

## 10. Project Reproducibility and Data Availability

The project repository contains the research protocol, chronological analysis logs, genome metadata, QC summaries, comparative BGC tables, candidate summaries, figures and analysis scripts.

Key reproducibility files include:

- `docs/research_protocol.md`
- `docs/day1_analysis_log.md`
- `docs/day2_analysis_log.md`
- `docs/day3_analysis_log.md`
- `data/metadata/genome_metadata.csv`
- `data/metadata/genome_qc_summary.csv`
- `results/statistics/antismash_summary.csv`
- `results/statistics/plasmid_bgc_summary.csv`
- `results/statistics/bgc_class_comparison.csv`
- `results/statistics/candidate_bgc_summary.csv`
- `scripts/compare_bgc_classes.py`
- `scripts/plot_bgc_heatmap.py`
- `scripts/create_candidate_summary.py`
- `figures/bgc_class_heatmap.png`
- `figures/bgc_class_heatmap.svg`

Raw genome downloads and full antiSMASH output directories were excluded from Git tracking because of their size. Their retrieval and processing details should be followed using the recorded accessions, protocol and analysis logs.

## References

1. Blin, K. et al. (2025). antiSMASH 8.0: extended gene cluster detection capabilities and analyses of chemistry, enzymology, and regulation. *Nucleic Acids Research*, 53(W1), W32–W38. https://doi.org/10.1093/nar/gkaf334

2. Zdouc, M. et al. (2025). MIBiG 4.0: advancing biosynthetic gene cluster curation through global collaboration. *Nucleic Acids Research*, 53(D1), D678–D690. https://doi.org/10.1093/nar/gkae1115

3. antiSMASH documentation. CompaRiPPson module: database comparisons and RiPP precursor peptide alignment interpretation. https://docs.antismash.secondarymetabolites.org/modules/comparippson/

4. NCBI RefSeq genome assemblies and associated BioProject/BioSample records, as listed in Section 3.1.
