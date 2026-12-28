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