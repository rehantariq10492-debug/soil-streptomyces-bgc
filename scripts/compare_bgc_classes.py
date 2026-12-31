from pathlib import Path
import re
import csv

# Project directories
input_dir = Path("results/statistics")
output_dir = Path("results/statistics")

strains = ["Sge12", "S8", "S465", "Qhu-G9", "Qhu_M48"]

# Store BGC class counts for each strain
data = {}

for strain in strains:
    file_path = input_dir / f"{strain}_BGC_classes.txt"
    strain_data = {}

    with file_path.open() as file:
        for line in file:
            match = re.search(
                r'^\s*(\d+)\s+/product="([^"]+)"',
                line
            )

            if match:
                count = int(match.group(1))
                bgc_class = match.group(2)
                strain_data[bgc_class] = count

    data[strain] = strain_data

# Get all unique BGC classes
all_classes = sorted(
    set().union(*(strain_data.keys() for strain_data in data.values()))
)

# Write comparative matrix
output_file = output_dir / "bgc_class_comparison.csv"

with output_file.open("w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["BGC_class"] + strains)

    for bgc_class in all_classes:
        row = [bgc_class]

        for strain in strains:
            row.append(data[strain].get(bgc_class, 0))

        writer.writerow(row)

print(f"Comparison matrix saved: {output_file}")
print(f"Total unique BGC classes: {len(all_classes)}")

# Calculate total BGC regions per strain
print("\nTotal BGC regions per strain:")

for strain in strains:
    total = sum(data[strain].values())
    print(f"{strain}: {total}")

# Calculate class-level statistics
print("\nBGC class distribution:")

for bgc_class in all_classes:
    total = 0
    strain_count = 0

    for strain in strains:
        count = data[strain].get(bgc_class, 0)
        total += count

        if count > 0:
            strain_count += 1

    print(
        f"{bgc_class}: {total} regions "
        f"in {strain_count} strains"
    )

# Identify shared and strain-specific classes
shared_classes = []
unique_classes = []

for bgc_class in all_classes:
    present = 0

    for strain in strains:
        if data[strain].get(bgc_class, 0) > 0:
            present += 1

    if present == 5:
        shared_classes.append(bgc_class)

    if present == 1:
        unique_classes.append(bgc_class)

print("\nClasses shared by all five strains:")
print(shared_classes)

print("\nClasses found in only one strain:")
print(unique_classes)
