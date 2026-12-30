# Research Protocol

## Title
Comparative Genome Mining of Soil-Derived Streptomyces for Underexplored Antibiotic Biosynthetic Gene Clusters

## 1. Background
Streptomyces are filamentous soil-associated bacteria known for producing
a wide diversity of secondary metabolites, including compounds with
antimicrobial activity.

Their genomes contain biosynthetic gene clusters (BGCs), which encode
the biosynthetic machinery responsible for producing natural products.

Comparative genome mining can help identify biosynthetic pathways
that may represent underexplored natural-product discovery opportunities.

## 2. Research Question
Do different soil-derived Streptomyces strains possess distinct
biosynthetic gene-cluster repertoires, and do some contain predicted
clusters with no close similarity to characterized natural-product BGCs?

## 3. Hypothesis

H1:
Soil-derived Streptomyces strains differ in their BGC repertoires,
and at least one strain contains a predicted BGC with no close match
to characterized natural-product clusters in the MIBiG database.

H0:
The selected soil-derived Streptomyces strains do not show meaningful
differences in their predicted BGC repertoires, and none contains a
BGC without a close match to characterized natural-product clusters
under the comparison criteria used.

## 4. Research Objectives
1. Collect five publicly available soil-derived Streptomyces genomes.
2. Assess genome assembly quality.
3. Predict BGCs using antiSMASH.
4. Classify BGCs by predicted biosynthetic type.
5. Compare predicted BGCs with characterized clusters in MIBiG.
6. Identify potentially underexplored BGC candidates.
7. Compare BGC repertoires among the selected strains.
8. Generate scientific figures and a research report.

## 5. Study Design
This is an exploratory computational comparative-genomics study.

The pilot dataset will contain five publicly available Streptomyces
genome assemblies with documented soil isolation sources.

Genome selection will consider:
- Reliable taxonomic identification.
- Documented soil isolation source.
- Public genome assembly availability.
- Assembly quality and completeness.
- Absence of duplicate isolate assemblies.

The exact inclusion criteria and selected genome accessions will
be documented before BGC analysis.

## 6. Computational Methods
1. Genome retrieval and metadata collection from NCBI.
2. Genome assembly quality assessment.
3. BGC prediction using antiSMASH.
4. Known-cluster comparison using antiSMASH comparison results
   and the MIBiG database.
5. Comparative analysis of BGC counts and predicted classes.
6. Visualization and descriptive statistical analysis.

## 7. Primary Measurements
- Total predicted BGCs per genome.
- Predicted BGC classes per genome.
- Number of NRPS and PKS clusters.
- Number of clusters with close known-cluster matches.
- Number of clusters without close known-cluster matches.
- Candidate BGC architecture and similarity evidence.

## 8. Interpretation
A predicted BGC without a close match to a characterized cluster
will be described as a potentially underexplored biosynthetic candidate.

A predicted BGC does not demonstrate that a compound is produced,
that it is chemically novel, or that it has antibiotic activity.

Experimental validation would be required to establish those claims.

## 9. Expected Deliverables
- Curated genome metadata table.
- Genome quality assessment.
- antiSMASH prediction results.
- Comparative BGC table.
- Candidate BGC shortlist.
- Scientific figures.
- Final research report.

## 10. Project Duration
Three-day exploratory computational research project:
30 December 2026 to 1 January 2027.

## 11. Reproducibility
Genome accessions, software versions, database versions,
analysis parameters and relevant scripts will be recorded.
