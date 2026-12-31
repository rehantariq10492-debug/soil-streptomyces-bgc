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

## 4. Preliminary comparative observations

1. Three strains (Sge12, S8 and Qhu_M48) contained CompareRiPPson matches to the same MIBiG reference, BGC0000553.3.
2. S8 showed the highest observed peptide match count for this reference (21).
3. Qhu-G9 contained a match to a different reference, BGC0002120.3, associated with nocathioamide A.
4. S465 had no accession detected in the searched MIBiG CompareRiPPson results.
5. The detected matches indicate peptide-level sequence relationships and do not establish whole-cluster similarity.

## 5. Scientific limitations

- CompareRiPPson evaluates RiPP-related peptide sequence relationships; its match count is not a whole-BGC similarity percentage.
- A high peptide match count does not prove that the complete biosynthetic gene cluster is conserved.
- A MIBiG reference match does not establish production of the associated natural product.
- No chemical, metabolomic or antimicrobial activity experiments were conducted.
- Absence of a detected MIBiG accession in this search does not establish absence of related biosynthetic potential.
- KnownClusterBlast results were not detected in the inspected JSON outputs. Further inspection of antiSMASH HTML reports and execution settings would be required before making broader claims about known-cluster comparisons.

## 6. Overall conclusion

The five soil-derived *Streptomyces* genomes showed different detected MIBiG CompareRiPPson reference patterns. Three strains shared a peptide-level match to the SRO15-2212 reference, while Qhu-G9 matched a different lanthipeptide reference. S465 had no MIBiG accession detected in the searched results.

These findings provide preliminary comparative evidence for variation in RiPP-associated peptide sequences across the selected genomes. They do not establish novel antibiotic production or chemical novelty.
