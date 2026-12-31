# Day 2 Analysis Log

## Project
**Comparative Genome Mining of Soil-Derived *Streptomyces* for Underexplored Antibiotic Biosynthetic Gene Clusters**

**Date:** 31 December 2026  
**Analysis stage:** Comparative BGC annotation and MIBiG peptide-level comparison  
**Software:** antiSMASH 8.0.4  
**Database:** MIBiG 4.0

---

## 1. Objectives

1. Inspect antiSMASH JSON outputs for comparative annotation results.
2. Determine whether KnownClusterBlast results were available.
3. Identify CompareRiPPson annotations against MIBiG.
4. Extract distinct MIBiG accessions and associated peptide match counts.
5. Compare detected reference matches across the five soil-derived *Streptomyces* genomes.

## 2. Comparison-module availability

All five antiSMASH JSON files were inspected for `comparippson` and `knownclusterblast` strings.

| Strain | CompareRiPPson occurrences | KnownClusterBlast occurrences |
|---|---:|---:|
| Sge12 | 4 | 0 |
| S8 | 4 | 0 |
| S465 | 4 | 0 |
| Qhu-G9 | 8 | 0 |
| Qhu_M48 | 8 | 0 |

**Interpretation:** CompareRiPPson annotations were present in all five outputs. No KnownClusterBlast entries were detected using the searched string. This does not establish that the genomes lack known BGCs or similarities detectable by other methods.

## 3. MIBiG reference matches

MIBiG version 4.0 was identified in the CompareRiPPson database metadata.

| Strain | Query gene | MIBiG accession | Reference compound | BGC type | Match count |
|---|---|---|---|---|---:|
| Sge12 | ctg1_697 | BGC0000553.3 | SRO15-2212 | Lanthipeptide | 11 |
| S8 | ctg1_1986 | BGC0000553.3 | SRO15-2212 | Lanthipeptide | 21 |
| S465 | — | No accession detected | — | — | — |
| Qhu-G9 | ctg1_5557 | BGC0002120.3 | Nocathioamide A | Lanthipeptide | 5 |
| Qhu_M48 | ctg1_2666 | BGC0000553.3 | SRO15-2212 | Lanthipeptide | 12 |

### 3.1 Peptide sequence information

**Sge12 — SRO15-2212**
- Query peptide length: 24 aa
- Reference peptide length: 22 aa
- Match count: 11

**S8 — SRO15-2212**
- Query peptide length: 21 aa
- Reference peptide length: 22 aa
- Match count: 21
- The displayed query and reference sequences are identical.

**Qhu-G9 — Nocathioamide A**
- Query peptide length: 18 aa
- Reference peptide length: 51 aa
- Match count: 5

**Qhu_M48 — SRO15-2212**
- Query peptide length: 21 aa
- Reference peptide length: 22 aa
- Match count: 12

No MIBiG accession was detected for S465 using the accession search performed.

## 4. Comparative BGC Diversity Analysis

### 4.1 Objective

To compare the predicted BGC product-class distributions across five soil-derived *Streptomyces* genomes and identify shared and strain-specific biosynthetic classes.

### 4.2 Methodology

The five antiSMASH product-class summary files generated during Day 1 were parsed using a reproducible Python script.

**Product-class counting rule:** Only the first `/product=` annotation recorded for each antiSMASH region was included in the Day 1 summary files. Therefore, each region contributes to one primary product-class category in the comparative matrix. Additional product annotations in multi-product regions are not separately counted in this matrix.

**Analysis script:** `scripts/compare_bgc_classes.py`

The script:
- Extracted BGC product-class counts for each strain.
- Combined all detected classes into a comparative matrix.
- Assigned zero to classes absent from a strain.
- Calculated total BGC regions per strain.
- Calculated total abundance and strain distribution of each class.
- Identified classes shared by all five strains and classes detected in only one strain.

**Output:** `results/statistics/bgc_class_comparison.csv`

### 4.3 Overall BGC Diversity

| Strain | Predicted BGC regions |
|---|---:|
| Sge12 | 41 |
| S8 | 36 |
| S465 | 47 |
| Qhu-G9 | 36 |
| Qhu_M48 | 33 |
| **Total** | **193** |

A total of 33 distinct antiSMASH product-class labels were detected across the five genomes.

### 4.4 Most Abundant BGC Classes

| BGC class | Total regions |
|---|---:|
| Terpene | 34 |
| T1PKS | 19 |
| NI-siderophore | 14 |
| NRPS | 13 |
| NRPS-like | 12 |
| RiPP-like | 12 |
| Terpene-precursor | 11 |
| Ectoine | 9 |

Terpene was the most abundant predicted class, with 34 regions across the five genomes.

### 4.5 Classes Shared Across All Five Strains

Eight product classes were detected in every genome:

1. NI-siderophore
2. NRPS
3. RiPP-like
4. T1PKS
5. T3PKS
6. Ectoine
7. Terpene
8. Terpene-precursor

### 4.6 Strain-Specific Classes

The following product classes were detected in only one of the five selected genomes:

| Strain | Classes |
|---|---|
| Sge12 | CDPS, hglE-KS, lanthipeptide-class-iv |
| S8 | RRE-containing, transAT-PKS |
| S465 | Crocagin, hserlactone, oligosaccharide |
| Qhu-G9 | Lanthipeptide-class-i, phosphoglycolipid |
| Qhu_M48 | Linaridin |

These classes are specific to this five-genome dataset and are not necessarily globally unique.

### 4.7 Preliminary Interpretation

- S465 had the largest predicted BGC repertoire, with 47 regions, including nine T1PKS regions.
- Qhu_M48 had nine terpene regions, the highest count among the five strains, despite having the fewest total regions.
- Terpene-associated regions were widespread across all five genomes.
- Differences in product-class distributions indicate variation in predicted biosynthetic potential among the selected strains.

### 4.8 Limitations

- antiSMASH product classes represent computational predictions, not experimentally confirmed metabolites.
- Shared product-class labels do not establish that the corresponding BGCs are homologous or produce identical compounds.
- A class detected in only one selected genome is not necessarily globally unique or novel.
- BGC abundance alone cannot establish antibiotic activity, chemical novelty or production under laboratory conditions.

### 4.9 Reproducibility

The comparative analysis was generated using:

- `scripts/compare_bgc_classes.py`
- Five existing `*_BGC_classes.txt` files.
- `results/statistics/bgc_class_comparison.csv`

The Python script can regenerate the comparative matrix and summary statistics from the existing antiSMASH class files.

**Comparative visualisation:**

- Script: `scripts/plot_bgc_heatmap.py`
- Figure: `figures/bgc_class_heatmap.png`
- Vector figure: `figures/bgc_class_heatmap.svg`

The heatmap displays the 33 primary BGC product classes across all five strains. Cell values represent the number of predicted regions assigned to each primary product class.

## 5. Candidate BGC Identification and Region-Level Assessment

### 5.1 Objective

Following comparative BGC-class analysis, candidate regions were examined to identify biosynthetic clusters warranting further investigation.

Candidate assessment considered:
- Whether the predicted BGC class was specific to one strain within the five-genome dataset.
- antiSMASH product predictions and candidate-cluster architecture.
- Core biosynthetic genes and associated domain annotations.
- Additional biosynthetic, regulatory and transport-related genes.
- Region boundaries, contig-edge status and plasmid association.
- Available MIBiG comparison evidence.

Strain-specificity refers only to the five selected genomes and does not establish global novelty.

### 5.2 Sge12 Candidate Regions

**Region 006 – CDPS**

- Accession: NZ_CP020555.1.region006.gbk
- Region length: 20,741 bp.
- Predicted product: CDPS.
- Core biosynthetic gene: ctg1_308.
- Supporting domain: CDPS (E-value 4.3e-86; bitscore 286.8).
- Nearby annotations include a cytochrome P450, an alpha/beta hydrolase-related protein and regulatory genes.

The CDPS domain provides strong support for the antiSMASH prediction. The neighbouring genes may contribute to associated biosynthetic functions, but their roles have not been established.

**Region 014 – Lanthipeptide class IV**

- Accession: NZ_CP020555.1.region014.gbk
- Region length: 22,805 bp.
- Predicted product: lanthipeptide-class-iv.
- Core gene: ctg1_858.
- Supporting domains: Pkinase (E-value 7.1e-16) and LANC_like (E-value 1.9e-35).
- A nearby small ORF, ctg1_857, encodes a 42-amino-acid protein containing cysteine and serine residues.

The core-domain evidence supports the predicted lanthipeptide-associated region. The small ORF is a possible precursor candidate requiring further investigation; its role has not been confirmed.

**Region 017 – hglE-KS and T1PKS**

- Accession: NZ_CP020555.1.region017.gbk
- Region length: 51,626 bp.
- Predicted products: hglE-KS and T1PKS.
- Candidate architecture: interleaved.
- Core genes: ctg1_1195 and ctg1_1196.
- Supporting domains include HglE, PKS_KS and PKS_AT.

The two overlapping protocluster predictions suggest a complex polyketide-associated region. The interleaved annotation should not be interpreted as proof of a single experimentally validated biosynthetic pathway.

### 5.3 S8 Candidate Regions

**Region 022 – RRE-containing and azole-containing RiPP**

- Accession: NZ_CP015362.1.region022.gbk
- Region length: 34,961 bp.
- Predicted products: RRE-containing and azole-containing-RiPP.
- Candidate architecture: neighbouring, with separate single-product candidate annotations.
- Key genes include ctg1_3943, containing RRE-associated domains, and ctg1_3944, containing TIGR03604 and YcaO domains.
- Additional lantipeptide-associated domains occur in nearby genes.

The region contains multiple RiPP-associated biosynthetic signatures. However, the two protoclusters are separately predicted and should not automatically be interpreted as one biosynthetic pathway.

**Region 026 – RRE-containing**

- Accession: NZ_CP015362.1.region026.gbk
- Region length: 20,294 bp.
- Predicted product: RRE-containing.
- Candidate architecture: single.
- Core gene: ctg1_4625.
- Supporting domains: PqqD_RRE (E-value 6.7e-09) and Stand_Alone_Lasso_RRE (E-value 5.2e-08).
- Additional biosynthetic evidence includes an AMP-binding domain in ctg1_4628.

Both RRE profile matches occur in the same protein. The broad antiSMASH detection rule does not establish a specific RiPP family. This region is retained as a secondary candidate for further investigation.

**Region 033 – Chemical-hybrid PKS/NRPS region**

- Accession: NZ_CP015362.1.region033.gbk
- Region length: 66,342 bp.
- Original chromosome coordinates: 7,320,888–7,387,230.
- Predicted products: transAT-PKS, NRPS, T1PKS and PKS-like.
- Candidate architecture: chemical_hybrid.
- Four protoclusters are annotated.
- Major biosynthetic genes include ctg1_6231 and ctg1_6232.

The large protein encoded by ctg1_6231 contains:
- Condensation domain.
- AMP-binding domain.
- PCP domain.
- Trans-AT KS domains.
- Trans-AT docking domain.
- Methyltransferase and ACP domains.

The AMP-binding domain has a predicted glycine substrate specificity. A PKS module has a predicted malonyl-to-methylmalonyl substrate pairing.

The combination of NRPS and transAT-PKS machinery provides strong evidence for a complex hybrid biosynthetic region. This is a high-priority candidate for further investigation, although the predicted product and biological activity remain unknown.

### 5.4 S465 Candidate Regions

**Region 006 – hserlactone**

- Accession: NZ_CP114036.1.region006.gbk
- Region length: 20,768 bp.
- Predicted product: hserlactone.
- Core gene: ctg1_923.
- Supporting domain: Autoind_synth (E-value 9.5e-05; bitscore 20.8).
- Nearby annotations include regulatory proteins, a sensor histidine kinase and an acyltransferase.

The core-domain score is relatively weak compared with several other candidates. This region is therefore assigned lower priority pending additional sequence-level investigation.

**Region 022 – Oligosaccharide**

- Accession: NZ_CP114036.1.region022.gbk
- Region length: 53,857 bp.
- Predicted product: oligosaccharide.
- Core region: 10,001–43,857 within the extracted region.
- Detection rule includes repeated glycosyltransferase-associated domains and an MGT score threshold.
- Supporting annotations include Glycos_transf_1, Glycos_transf_2 and MGT domains.

The region also contains transposase and phage-integrase annotations. These features warrant caution when interpreting the full region as one functional biosynthetic unit. This candidate is retained for further investigation.

**Region 035 – Crocagin and T1PKS**

- Accession: NZ_CP114036.1.region035.gbk
- Region length: 58,881 bp.
- Predicted products: Crocagin and T1PKS.
- Candidate architecture: neighbouring, with separate Crocagin and T1PKS protoclusters.
- Crocagin-associated core domains include PhyH and Carbam_trans_N.
- Supporting annotations include SPASM and additional biosynthetic enzymes.
- The T1PKS protocluster contains a large PKS-associated gene, ctg1_6616.

The Crocagin prediction is supported by the required detection-rule domains. The neighbouring T1PKS protocluster represents an additional biosynthetic prediction, but its relationship to Crocagin biosynthesis remains unresolved.

This region is a high-priority candidate for further investigation.

### 5.5 Qhu-G9 Candidate Regions

**Plasmid region 002 – Lanthipeptide class I**

- Accession: NZ_CP114282.1.region002.gbk
- Replicon: plasmid.
- Region length: 21,943 bp.
- Predicted product: lanthipeptide-class-i.
- Core genes: ctg2_48 and ctg2_49.
- Supporting domains: LanC-like and Lant_dehydr_C.

The adjacent core biosynthetic genes support the predicted lanthipeptide-associated region. Several transposase annotations occur nearby, but their presence does not independently establish horizontal gene transfer.

The plasmid association makes this region particularly interesting for comparative investigation.

**Chromosome region 010 – Phosphoglycolipid and terpene**

- Accession: NZ_CP114283.1.region010.gbk
- Replicon: chromosome.
- Region length: 28,751 bp.
- Predicted products: phosphoglycolipid and terpene.
- Candidate architecture: interleaved.
- Supporting genes include ctg1_3973 and ctg1_3980 (MoeGT), ctg1_3977 (MoeO5) and ctg1_3976 (T2TS).

The MoeGT and MoeO5 domain annotations provide strong support for the phosphoglycolipid-associated prediction, while T2TS supports the terpene prediction.

The two protoclusters are separately predicted within an interleaved candidate annotation. Their functional relationship remains unresolved.

This region is a high-priority candidate for further investigation.

### 5.6 Qhu_M48 Candidate Region

**Plasmid region 002 – Linaridin, NRPS-like and NRPS**

- Accession: NZ_CP195433.1.region002.gbk
- Replicon: plasmid.
- Region length: 54,845 bp.
- Predicted products: linaridin, NRPS-like and NRPS.
- Candidate architecture: neighbouring biosynthetic predictions.
- Linaridin core gene: ctg2_146.
- Supporting domain: CypI (E-value 1.7e-34; bitscore 112.5).
- Nearby genes include a methyltransferase, an ABC transporter-related protein and a dehydrogenase.

The linaridin protocluster is not itself annotated as being at a contig edge, although the overall extracted region is marked as contig-edge associated. The wider region also contains NRPS and NRPS-like predictions.

This is a promising plasmid-associated RiPP candidate. Its precursor peptide has not been confidently identified, and the complete region may be affected by its contig-edge status.

### 5.7 Preliminary Candidate Prioritisation

Based on the available antiSMASH annotations and inspected gene/domain evidence, the following candidates warrant further attention:

**High priority**
- S8 region033: complex transAT-PKS/NRPS chemical-hybrid architecture.
- S465 region035: Crocagin and T1PKS predictions with supporting core domains.
- Qhu-G9 chromosome region010: phosphoglycolipid and terpene predictions with supporting biosynthetic domains.
- S8 region022: multiple RiPP-associated biosynthetic signatures.
- Sge12 region017: hglE-KS/T1PKS interleaved region with supporting biosynthetic domains.

**Additional candidates**
- Sge12 region014: lanthipeptide-class-IV prediction.
- Qhu-G9 plasmid region002: lanthipeptide-class-I prediction.
- Qhu_M48 plasmid region002: linaridin-associated prediction.
- Sge12 region006: CDPS prediction.
- S465 region022: oligosaccharide prediction.
- S8 region026: RRE-containing RiPP prediction.

**Lower priority**
- S465 region006: hserlactone prediction with relatively weak core-domain support.

This ranking is preliminary and reflects computational evidence, not experimentally established novelty or biological activity.

### 5.8 MIBiG Comparison and Interpretation

CompareRiPPson identified peptide-level matches in Sge12, S8, Qhu-G9 and Qhu_M48. These matches were described in Section 3.

Importantly, the detected peptide matches have not been assigned to the candidate regions assessed above unless their genomic locus explicitly supports that relationship. The previously detected CompareRiPPson matches must not be interpreted as whole-cluster similarity results.

KnownClusterBlast results were not detected in the inspected antiSMASH JSON outputs. Consequently, whole-cluster similarity to MIBiG remains unresolved for the candidates in this analysis.

No candidate is therefore classified as a confirmed novel BGC or novel antibiotic.

### 5.9 Overall Candidate Assessment

The five-genome comparison identified several promising biosynthetic regions with diverse predicted architectures, including hybrid PKS/NRPS systems, RiPP-associated clusters, terpene-associated regions and plasmid-associated predictions.

The strongest candidates for subsequent investigation are those with multiple supporting biosynthetic domains and clearly defined candidate-cluster architecture.

Further investigation should include more comprehensive reference-cluster comparison, sequence-level examination of core biosynthetic genes and, where possible, experimental validation.

**Candidate summary output:**

- Generation script: `scripts/create_candidate_summary.py`
- Output: `results/statistics/candidate_bgc_summary.csv`
- Total assessed regions: 12
- High-priority candidates: 5
- Additional candidates: 6
- Low-priority candidates: 1

The summary consolidates the predicted products, replicon locations, preliminary priorities, supporting domain evidence and limitations for each assessed region.

## 6. Preliminary Comparative Observations

1. Three strains (Sge12, S8 and Qhu_M48) contained CompareRiPPson matches to the same MIBiG reference, BGC0000553.3.
2. S8 showed the highest observed peptide match count for this reference (21).
3. Qhu-G9 contained a match to a different reference, BGC0002120.3, associated with nocathioamide A.
4. S465 had no accession detected in the searched MIBiG CompareRiPPson results.
5. The detected matches indicate peptide-level sequence relationships and do not establish whole-cluster similarity.
6. Comparative product-class analysis identified 33 distinct classes across 193 predicted BGC regions, including eight classes shared by all five strains.

## 7. Scientific limitations

- CompareRiPPson evaluates RiPP-related peptide sequence relationships; its match count is not a whole-BGC similarity percentage.
- A high peptide match count does not prove that the complete biosynthetic gene cluster is conserved.
- A MIBiG reference match does not establish production of the associated natural product.
- antiSMASH product-class predictions do not confirm metabolite production or biological activity.
- No chemical, metabolomic or antimicrobial activity experiments were conducted.
- Absence of a detected MIBiG accession in this search does not establish absence of related biosynthetic potential.
- KnownClusterBlast results were not detected in the inspected JSON outputs. Further inspection of antiSMASH HTML reports and execution settings would be required before making broader claims about known-cluster comparisons.

## 8. Overall conclusion

The five soil-derived *Streptomyces* genomes showed variation in their predicted BGC repertoires and detected MIBiG CompareRiPPson reference patterns.

A total of 193 predicted BGC regions representing 33 distinct product classes were identified. Eight classes were shared across all five genomes, while eleven classes were detected in only one selected strain. S465 had the largest predicted BGC repertoire, whereas Qhu_M48 had the highest terpene-region count.

Three strains shared a peptide-level match to the SRO15-2212 reference, while Qhu-G9 matched a different lanthipeptide reference. S465 had no MIBiG accession detected in the searched results.

Together, these findings provide a preliminary comparative assessment of biosynthetic diversity and a foundation for selecting candidate regions for further investigation. They do not establish novel antibiotic production or chemical novelty.
