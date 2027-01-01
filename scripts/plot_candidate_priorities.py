from pathlib import Path
import csv
import matplotlib.pyplot as plt

# Project paths
input_file = Path("results/statistics/candidate_bgc_summary.csv")
output_dir = Path("figures")
output_dir.mkdir(exist_ok=True)

# Read candidate summary
candidates = []

with input_file.open(newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        candidates.append(row)

# Sort candidates by priority and strain
priority_order = {
    "High": 0,
    "Additional": 1,
    "Low": 2
}

candidates.sort(
    key=lambda row: (
        priority_order[row["Priority"]],
        row["Strain"],
        row["Region"]
    )
)

# Prepare plotting data
priority_positions = {
    "Low": 0,
    "Additional": 1,
    "High": 2
}

labels = [
    f'{row["Strain"]} | {row["Region"]} | {row["Predicted_products"]}'
    for row in candidates
]

positions = list(range(len(candidates)))

# Create figure
fig, ax = plt.subplots(figsize=(12, 9))

for priority in ["High", "Additional", "Low"]:
    selected = [
        i for i, row in enumerate(candidates)
        if row["Priority"] == priority
    ]

    ax.scatter(
        [priority_positions[priority]] * len(selected),
        selected,
        label=priority,
        s=90
    )

# Axis labels
ax.set_yticks(positions)
ax.set_yticklabels(labels)
ax.invert_yaxis()

ax.set_xticks([0, 1, 2])
ax.set_xticklabels(["Low", "Additional", "High"])

ax.set_xlabel("Exploratory candidate priority")
ax.set_ylabel("Strain, region and predicted products")
ax.set_title(
    "Prioritisation of 12 Candidate Biosynthetic Gene Cluster Regions"
)

ax.legend(title="Priority classification")
ax.grid(axis="x", linestyle="--", alpha=0.4)

fig.tight_layout()

# Save PNG and SVG
fig.savefig(
    output_dir / "candidate_bgc_prioritisation.png",
    dpi=300,
    bbox_inches="tight"
)

fig.savefig(
    output_dir / "candidate_bgc_prioritisation.svg",
    bbox_inches="tight"
)

plt.close(fig)

# Report priority totals
print("Candidate prioritisation figure generated successfully.")

for priority in ["High", "Additional", "Low"]:
    count = sum(
        1 for row in candidates
        if row["Priority"] == priority
    )
    print(f"{priority}: {count}")

print(f"Total candidates: {len(candidates)}")
