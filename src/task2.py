import csv
import json
from pathlib import Path

# Define file paths
DATA_DIR = Path(__file__).resolve().parent.parent / "data"

csv_path = DATA_DIR / "employees.csv"
json_path = DATA_DIR / "employees.json"
high_earners_path = DATA_DIR / "high_earners.csv"

# Read employee CSV
employees = []

with open(csv_path, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["id"] = int(row["id"])
        row["salary"] = int(row["salary"])
        employees.append(row)

# Write employee data to JSON
with open(json_path, "w", encoding="utf-8") as file:
    json.dump(employees, file, indent=4)


high_earners = [
    emp for emp in employees
    if emp["salary"] > 50000
]


with open(high_earners_path, "w", newline="", encoding="utf-8") as file:
    fieldnames = ["id", "name", "department", "salary", "city"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(high_earners)

print("----- File Handling -----")
print(f"Rows read: {len(employees)} | High earners: {len(high_earners)}")
print("employees.json created successfully")
print("high_earners.csv created successfully")

