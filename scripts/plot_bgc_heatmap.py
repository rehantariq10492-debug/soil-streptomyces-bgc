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

    rows = []
    for row in reader:
        values = [int(row[strain]) for strain in strains]
        rows.append((row["BGC_class"], values))

# Sort classes by total abundance
rows.sort(key=lambda item: sum(item[1]), reverse=True)

classes = [item[0] for item in rows]
matrix = np.array([item[1] for item in rows])

# Create heatmap
fig, ax = plt.subplots(figsize=(10, 12))

image = ax.imshow(
    matrix,
    aspect="auto",
    cmap="YlGnBu",
    interpolation="nearest"
)

# Axis labels
ax.set_xticks(range(len(strains)))
ax.set_xticklabels(strains, rotation=35, ha="right")

ax.set_yticks(range(len(classes)))
ax.set_yticklabels(classes)

ax.set_xlabel("Streptomyces strains")
ax.set_ylabel("Primary BGC product class")
ax.set_title(
    "Comparative BGC Class Distribution\n"
    "Five Soil-Derived Streptomyces Genomes"
)

# Display individual counts
for i in range(len(classes)):
    for j in range(len(strains)):
        value = matrix[i, j]
        ax.text(
            j, i, str(value),
            ha="center",
            va="center",
            color="white" if value >= 4 else "black",
            fontsize=8
        )

# Color scale
colorbar = fig.colorbar(image, ax=ax)
colorbar.set_label("Number of predicted BGC regions")

fig.tight_layout()

# Save publication-quality outputs
fig.savefig(
    output_dir / "bgc_class_heatmap.png",
    dpi=300,
    bbox_inches="tight"
)

fig.savefig(
    output_dir / "bgc_class_heatmap.svg",
    bbox_inches="tight"
)

plt.close(fig)

print("Heatmap generated successfully.")
print("PNG: figures/bgc_class_heatmap.png")
print("SVG: figures/bgc_class_heatmap.svg")
print(f"Classes displayed: {len(classes)}")
print(f"Strains displayed: {len(strains)}")
