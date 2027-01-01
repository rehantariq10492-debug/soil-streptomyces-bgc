from pathlib import Path
import matplotlib.pyplot as plt

# Project paths
output_dir = Path("figures")
output_dir.mkdir(exist_ok=True)

# Verified antiSMASH BGC region counts
strains = ["Sge12", "S8", "S465", "Qhu-G9", "Qhu_M48"]
bgc_counts = [41, 36, 47, 36, 33]

# Create horizontal bar chart
fig, ax = plt.subplots(figsize=(9, 5))

bars = ax.barh(strains, bgc_counts)

# Display values at the end of each bar
for bar, count in zip(bars, bgc_counts):
    ax.text(
        count + 0.5,
        bar.get_y() + bar.get_height() / 2,
        str(count),
        va="center",
        fontsize=10
    )

# Labels and title
ax.set_xlabel("Number of predicted BGC regions")
ax.set_ylabel("Streptomyces strain")
ax.set_title(
    "Predicted BGC Abundance Across Five Soil-Derived Streptomyces Genomes"
)

ax.set_xlim(0, 55)
ax.invert_yaxis()

fig.tight_layout()

# Save PNG and SVG
fig.savefig(
    output_dir / "bgc_abundance.png",
    dpi=300,
    bbox_inches="tight"
)

fig.savefig(
    output_dir / "bgc_abundance.svg",
    bbox_inches="tight"
)

plt.close(fig)

print("BGC abundance figure generated successfully.")
print("PNG: figures/bgc_abundance.png")
print("SVG: figures/bgc_abundance.svg")
print(f"Total BGC regions: {sum(bgc_counts)}")
