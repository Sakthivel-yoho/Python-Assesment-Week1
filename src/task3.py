import numpy as np

print("----- NumPy Array Operations -----")

# Marks of 4 students in 3 subjects
marks = np.array([
    [80, 75, 90],
    [65, 85, 70],
    [90, 95, 85],
    [70, 80, 75]
])

print("Marks array:")
print(marks)

# Array shape
print("\nShape:", marks.shape)

# Student averages
student_averages = np.mean(marks, axis=1)
print("\nStudent averages:", np.round(student_averages, 2))

# Subject averages
subject_averages = np.mean(marks, axis=0)
print("Subject averages:", np.round(subject_averages, 2))

# Broadcasting: add 5 grace marks
grace_marks = marks + 5

print("\nMarks after adding 5 grace marks:")
print(grace_marks)

# Weighted scores using dot product
weights = np.array([0.3, 0.3, 0.4])

weighted_scores = np.dot(marks, weights)

print("\nSubject weights:", weights)
print("Weighted scores:", weighted_scores)


import pandas as pd
from pathlib import Path

print("\n----- Pandas DataFrame Exploration -----")

# Define dataset path
DATA_DIR = Path(__file__).resolve().parent.parent / "data"

# Load employee dataset
df = pd.read_csv(DATA_DIR / "employees.csv")

# Display complete dataset
print("\nEmployee DataFrame:")
print(df)

# Display first five rows
print("\nFirst 5 rows:")
print(df.head())

# Display DataFrame shape
print("\nShape:", df.shape)

# Dataset information
print("\nDataset Information:")
df.info()

# Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# loc: label-based selection
print("\nUsing loc:")
print(df.loc[0:2, ["name", "salary"]])

# iloc: position-based selection
print("\nUsing iloc:")
print(df.iloc[0:3, 0:3])

# Filter employees earning above 50000
print("\nEmployees earning above 50000:")
print(df[df["salary"] > 50000])

# Filter Chennai employees
print("\nChennai Employees:")
print(df[df["city"] == "Chennai"])


print("\n----- Department Dataset -----")

# Load departments CSV
departments_df = pd.read_csv(DATA_DIR / "departments.csv")

print("\nDepartment DataFrame:")
print(departments_df)

print("\nDepartment DataFrame Shape:", departments_df.shape)

# Display department information
print("\nDepartment Information:")
departments_df.info()

# Calculate total department budget
print("\nTotal Budget:", departments_df["budget"].sum())

print("\n----- Data Cleaning and Preprocessing -----")

# Load dataset containing missing values and duplicates
dirty_df = pd.read_csv(DATA_DIR / "employees_dirty.csv")

print("\nBefore Cleaning:")
print(dirty_df)

# Check missing values
print("\nMissing Values:")
print(dirty_df.isnull().sum())

# Check duplicate rows
print("\nDuplicate Rows:", dirty_df.duplicated().sum())

# Remove duplicate rows
cleaned_df = dirty_df.drop_duplicates().copy()

# Calculate median salary
median_salary = cleaned_df["salary"].median()

print("\nMedian Salary:", median_salary)

# Fill missing salaries with median
cleaned_df["salary"] = cleaned_df["salary"].fillna(median_salary)

# Correct data types
cleaned_df["id"] = cleaned_df["id"].astype(int)
cleaned_df["salary"] = cleaned_df["salary"].astype(int)

cleaned_df["name"] = cleaned_df["name"].astype("string")
cleaned_df["department"] = cleaned_df["department"].astype("string")
cleaned_df["city"] = cleaned_df["city"].astype("string")

# Reset index
cleaned_df = cleaned_df.reset_index(drop=True)

print("\nAfter Cleaning:")
print(cleaned_df)

# Verify missing values
print("\nRemaining Missing Values:")
print(cleaned_df.isnull().sum())

# Verify duplicates
print("\nRemaining Duplicates:", cleaned_df.duplicated().sum())

# Display corrected data types
print("\nCorrected Data Types:")
print(cleaned_df.dtypes)

# Save cleaned dataset
cleaned_df.to_csv(DATA_DIR / "employees_cleaned.csv", index=False)

print("\nCleaned dataset saved successfully.")


print("\n----- GroupBy and Aggregation -----")

# Group employees by department
department_summary = cleaned_df.groupby("department").agg(
    headcount=("id", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
).reset_index()

# Round average salary to 2 decimal places
department_summary["average_salary"] = (
    department_summary["average_salary"].round(2)
)

print("\nDepartment-wise Summary:")
print(department_summary)

# Save department summary
department_summary.to_csv(
    DATA_DIR / "department_summary.csv",
    index=False
)

print("\nDepartment summary saved successfully.")



print("\n----- DataFrame Merging -----")

# Inner Join
inner_join = pd.merge(
    cleaned_df,
    departments_df,
    on="department",
    how="inner"
)

print("\nInner Join:")
print(inner_join)
print("Inner Join Shape:", inner_join.shape)

# Left Join
left_join = pd.merge(
    cleaned_df,
    departments_df,
    on="department",
    how="left"
)

print("\nLeft Join:")
print(left_join)
print("Left Join Shape:", left_join.shape)

# Outer Join
outer_join = pd.merge(
    cleaned_df,
    departments_df,
    on="department",
    how="outer",
    indicator=True
)

print("\nOuter Join:")
print(outer_join)
print("Outer Join Shape:", outer_join.shape)

# Identify departments with no employees
no_employees = outer_join[
    outer_join["_merge"] == "right_only"
][["department", "head", "budget"]]

print("\nDepartments with No Employees:")
print(no_employees.to_string(index=False))

# Save merged datasets
inner_join.to_csv(DATA_DIR / "inner_join.csv", index=False)
left_join.to_csv(DATA_DIR / "left_join.csv", index=False)
outer_join.to_csv(DATA_DIR / "outer_join.csv", index=False)

print("\nMerged datasets saved successfully.")


import matplotlib.pyplot as plt

print("\n----- Matplotlib Data Visualization -----")

# Define reports folder
REPORTS_DIR = DATA_DIR.parent / "reports"
REPORTS_DIR.mkdir(exist_ok=True)


plt.figure(figsize=(8, 5))

plt.bar(
    department_summary["department"],
    department_summary["average_salary"],
    color="steelblue",
    label="Average Salary"
)

plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary (INR)")
plt.legend()
plt.tight_layout()

plt.savefig(REPORTS_DIR / "bar_chart.png", dpi=300)
plt.close()

print("Bar chart saved successfully.")


plt.figure(figsize=(8, 5))

plt.hist(
    cleaned_df["salary"],
    bins=5,
    color="seagreen",
    edgecolor="black",
    label="Employee Salaries"
)

plt.title("Employee Salary Distribution")
plt.xlabel("Salary (INR)")
plt.ylabel("Number of Employees")
plt.legend()
plt.tight_layout()

plt.savefig(REPORTS_DIR / "histogram.png", dpi=300)
plt.close()

print("Histogram saved successfully.")



plt.figure(figsize=(8, 5))

plt.scatter(
    cleaned_df["id"],
    cleaned_df["salary"],
    color="purple",
    s=80,
    label="Employees"
)

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary (INR)")
plt.xticks(cleaned_df["id"])
plt.legend()
plt.tight_layout()

plt.savefig(REPORTS_DIR / "scatter_plot.png", dpi=300)
plt.close()

print("Scatter plot saved successfully.")




plt.figure(figsize=(8, 5))

students = ["Student 1", "Student 2", "Student 3", "Student 4"]

plt.plot(
    students,
    student_averages,
    marker="o",
    color="darkorange",
    linewidth=2,
    label="Average Marks"
)

plt.title("Student Average Marks")
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()

plt.savefig(REPORTS_DIR / "line_chart.png", dpi=300)
plt.close()

print("Line chart saved successfully.")