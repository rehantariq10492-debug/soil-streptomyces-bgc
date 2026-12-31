from pathlib import Path
import csv

output_file = Path("results/statistics/candidate_bgc_summary.csv")
output_file.parent.mkdir(parents=True, exist_ok=True)

columns = [
    "Strain",
    "Region",
    "Replicon",
    "Predicted_products",
    "Priority",
    "Supporting_evidence",
    "Limitations"
]

candidates = [
    [
        "Sge12", "region006", "Chromosome", "CDPS",
        "Additional",
        "CDPS domain in ctg1_308; E-value 4.3e-86",
        "Associated functions of neighbouring genes remain unresolved"
    ],
    [
        "Sge12", "region014", "Chromosome", "Lanthipeptide-class-IV",
        "Additional",
        "LANC_like domain in ctg1_858; E-value 1.9e-35; small nearby ORF ctg1_857",
        "Precursor peptide not confirmed; no whole-cluster MIBiG comparison"
    ],
    [
        "Sge12", "region017", "Chromosome", "hglE-KS; T1PKS",
        "High",
        "HglE, PKS_KS and PKS_AT domain evidence; interleaved protoclusters",
        "Product identity and relationship between protoclusters remain unresolved"
    ],
    [
        "S8", "region022", "Chromosome", "RRE-containing; azole-containing-RiPP",
        "High",
        "RRE-associated, YcaO and lantipeptide-associated domain signatures",
        "Neighbouring candidate annotation contains separate protoclusters"
    ],
    [
        "S8", "region026", "Chromosome", "RRE-containing",
        "Additional",
        "PqqD_RRE and Stand_Alone_Lasso_RRE profiles in ctg1_4625",
        "Broad detection rule; specific RiPP family not established"
    ],
    [
        "S8", "region033", "Chromosome",
        "transAT-PKS; NRPS; T1PKS; PKS-like",
        "High",
        "Chemical-hybrid architecture; NRPS and transAT-PKS domains in ctg1_6231",
        "Four protoclusters are grouped in one candidate cluster; product unknown"
    ],
    [
        "S465", "region006", "Chromosome", "hserlactone",
        "Low",
        "Autoind_synth domain in ctg1_923; E-value 9.5e-05",
        "Relatively weak core-domain support"
    ],
    [
        "S465", "region022", "Chromosome", "oligosaccharide",
        "Additional",
        "Glycos_transf_1, Glycos_transf_2 and MGT domains",
        "Broad region includes transposase and phage-integrase annotations"
    ],
    [
        "S465", "region035", "Chromosome", "Crocagin; T1PKS",
        "High",
        "Crocagin-associated PhyH and Carbam_trans_N domains; T1PKS evidence",
        "Separate neighbouring protoclusters; no product confirmation"
    ],
    [
        "Qhu-G9", "region002", "Plasmid", "Lanthipeptide-class-I",
        "Additional",
        "LanC-like and Lant_dehydr_C domains in core genes",
        "Precursor peptide not identified; plasmid context does not prove transfer"
    ],
    [
        "Qhu-G9", "region010", "Chromosome", "Phosphoglycolipid; terpene",
        "High",
        "MoeO5, MoeGT and T2TS domain evidence",
        "Interleaved protoclusters; functional relationship unresolved"
    ],
    [
        "Qhu_M48", "region002", "Plasmid",
        "Linaridin; NRPS-like; NRPS",
        "Additional",
        "CypI domain in ctg2_146; E-value 1.7e-34",
        "Overall region is contig-edge associated; precursor not confirmed"
    ]
]

with output_file.open("w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(columns)
    writer.writerows(candidates)

print("Candidate summary created successfully.")
print(f"Output: {output_file}")
print(f"Candidate regions: {len(candidates)}")
