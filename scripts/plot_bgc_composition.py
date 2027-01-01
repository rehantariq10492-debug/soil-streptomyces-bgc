from pathlib import Path
import csv
import matplotlib.pyplot as plt
import numpy as np

# Project paths
input_file = Path("results/statistics/bgc_class_comparison.csv")
output_dir = Path("figures")
output_dir.mkdir(exist_ok=True)

# Read comparative BGC matrix
with input_file.open(newline="") as file:
    reader = csv.DictReader(file)
    strains = reader.fieldnames[1:]

    classes = []
    data = {strain: [] for strain in strains}

    for row in reader:
        classes.append(row["BGC_class"])

        for strain in strains:
            data[strain].append(int(row[strain]))

# Convert data into a numerical matrix
matrix = np.array([data[strain] for strain in strains])

# Create stacked bar chart
fig, ax = plt.subplots(figsize=(12, 7))

bottom = np.zeros(len(strains))

for i, bgc_class in enumerate(classes):
    values = matrix[:, i]

    ax.bar(
        strains,
        values,
        bottom=bottom,
        label=bgc_class
    )

    bottom += values

# Labels and title
ax.set_xlabel("Streptomyces strains")
ax.set_ylabel("Number of predicted BGC regions")
ax.set_title(
    "BGC Product-Class Composition Across Five Soil-Derived Streptomyces Genomes"
)

ax.legend(
    title="Primary BGC product class",
    bbox_to_anchor=(1.02, 1),
    loc="upper left",
    fontsize=8
)

ax.set_ylim(0, 55)

fig.tight_layout()

# Save PNG and SVG
fig.savefig(
    output_dir / "bgc_class_composition.png",
    dpi=300,
    bbox_inches="tight"
)

fig.savefig(
    output_dir / "bgc_class_composition.svg",
    bbox_inches="tight"
)

plt.close(fig)

print("BGC composition figure generated successfully.")
print("PNG: figures/bgc_class_composition.png")
print("SVG: figures/bgc_class_composition.svg")
print(f"Product classes displayed: {len(classes)}")
print(f"Total BGC regions: {int(matrix.sum())}")
