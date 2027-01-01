from pathlib import Path
import csv
import matplotlib.pyplot as plt
import numpy as np

# Project paths
statistics_dir = Path("results/statistics")
output_dir = Path("figures")
output_dir.mkdir(exist_ok=True)

# Read total BGC region counts
with (statistics_dir / "antismash_summary.csv").open(newline="") as file:
    reader = csv.DictReader(file)
    total_counts = {
        row["Strain"]: int(row["BGC_Regions"])
        for row in reader
    }

# Read plasmid-associated BGC counts
with (statistics_dir / "plasmid_bgc_summary.csv").open(newline="") as file:
    reader = csv.DictReader(file)
    plasmid_counts = {
        row["Strain"]: int(row["Plasmid_BGC_Regions"])
        for row in reader
    }

strains = list(total_counts.keys())

plasmid = np.array([plasmid_counts[strain] for strain in strains])
total = np.array([total_counts[strain] for strain in strains])
chromosome = total - plasmid

# Create stacked bar chart
fig, ax = plt.subplots(figsize=(9, 6))

ax.bar(strains, chromosome, label="Chromosome-associated")
ax.bar(
    strains,
    plasmid,
    bottom=chromosome,
    label="Plasmid-associated"
)

# Display total counts above each bar
for i, count in enumerate(total):
    ax.text(i, count + 0.7, str(count), ha="center", fontsize=10)

ax.set_xlabel("Streptomyces strains")
ax.set_ylabel("Number of predicted BGC regions")
ax.set_title(
    "Chromosomal and Plasmid-Associated BGC Distribution"
)

ax.set_ylim(0, 55)
ax.legend(title="Replicon")

fig.tight_layout()

# Save PNG and SVG
fig.savefig(
    output_dir / "replicon_bgc_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

fig.savefig(
    output_dir / "replicon_bgc_distribution.svg",
    bbox_inches="tight"
)

plt.close(fig)

print("Replicon distribution figure generated successfully.")
print(f"Chromosome-associated regions: {int(chromosome.sum())}")
print(f"Plasmid-associated regions: {int(plasmid.sum())}")
print(f"Total regions: {int(total.sum())}")
