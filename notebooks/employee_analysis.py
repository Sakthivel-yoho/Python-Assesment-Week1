#!/usr/bin/env python
# coding: utf-8

# # Employee Data Analysis
# 
# ## Week 1 – Python and Data Engineering Assessment
# 
# ### Objective
# Analyze employee salaries, department headcount,
# data quality and salary distribution using Python,
# NumPy, Pandas and Matplotlib.

# In[1]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from IPython.display import display

DATA_DIR = Path.cwd() / "data"

# Handle execution from the notebooks directory
if not DATA_DIR.exists():
    DATA_DIR = Path.cwd().parent / "data"

print("Libraries imported successfully.")


# ## 1. NumPy Array Operations
# Calculate student averages, subject averages,
# grace marks and weighted scores.

# In[2]:


marks = np.array([
    [80, 75, 90],
    [65, 85, 70],
    [90, 95, 85],
    [70, 80, 75]
])

print("Shape:", marks.shape)
print("Student averages:", marks.mean(axis=1))
print("Subject averages:", marks.mean(axis=0))
print("Grace marks:\n", marks + 5)

weights = np.array([0.3, 0.3, 0.4])
print("Weighted scores:", np.dot(marks, weights))


# ## 2. Employee Dataset Exploration
# Load the employee dataset and examine its structure,
# statistics and filtering operations.

# In[3]:


df = pd.read_csv(DATA_DIR / "employees.csv")

display(df)

print("Shape:", df.shape)

df.info()

display(df.describe())


# In[4]:


# Label-based selection
display(df.loc[0:2, ["name", "salary"]])

# Position-based selection
display(df.iloc[0:3, 0:3])

# High earners
display(df[df["salary"] > 50000])

# Chennai employees
display(df[df["city"] == "Chennai"])


# ## 3. Data Cleaning
# Handle missing salaries, remove duplicate records
# and correct column data types.

# In[5]:


dirty_df = pd.read_csv(DATA_DIR / "employees_dirty.csv")

print("Missing values before cleaning:")
print(dirty_df.isnull().sum())

print("Duplicates:", dirty_df.duplicated().sum())

cleaned_df = dirty_df.drop_duplicates().copy()

median_salary = cleaned_df["salary"].median()

cleaned_df["salary"] = cleaned_df["salary"].fillna(
    median_salary
)

cleaned_df = cleaned_df.astype({
    "id": int,
    "salary": int,
    "name": "string",
    "department": "string",
    "city": "string"
})

cleaned_df = cleaned_df.reset_index(drop=True)

display(cleaned_df)

print("Missing values:", cleaned_df.isnull().sum().sum())
print("Remaining duplicates:", cleaned_df.duplicated().sum())


# ## 4. Department-wise Aggregation
# Calculate headcount, average salary and maximum
# salary for each department.

# In[6]:


department_summary = cleaned_df.groupby("department").agg(
    headcount=("id", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
).reset_index()

department_summary["average_salary"] = (
    department_summary["average_salary"].round(2)
)

display(department_summary)


# ## 5. DataFrame Merging
# Perform inner, left and outer joins to combine
# employee and department information.

# In[7]:


departments_df = pd.read_csv(DATA_DIR / "departments.csv")

inner_join = pd.merge(
    cleaned_df, departments_df,
    on="department", how="inner"
)

left_join = pd.merge(
    cleaned_df, departments_df,
    on="department", how="left"
)

outer_join = pd.merge(
    cleaned_df, departments_df,
    on="department", how="outer",
    indicator=True
)

print("Inner Join:", inner_join.shape)
display(inner_join)

print("Left Join:", left_join.shape)
display(left_join)

print("Outer Join:", outer_join.shape)
display(outer_join)

print("Departments with no employees:")
display(outer_join[outer_join["_merge"] == "right_only"])


# ## 6. Data Visualization
# Visualize department salaries, salary distribution,
# employee salaries and student performance.

# In[8]:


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
plt.show()


# In[9]:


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
plt.show()


# In[10]:


plt.figure(figsize=(8, 5))

plt.scatter(
    cleaned_df["id"],
    cleaned_df["salary"],
    color="purple",
    label="Employees"
)

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary (INR)")
plt.legend()
plt.show()


# In[11]:


plt.figure(figsize=(8, 5))

plt.plot(
    ["Student 1", "Student 2", "Student 3", "Student 4"],
    marks.mean(axis=1),
    marker="o",
    color="darkorange",
    label="Average Marks"
)

plt.title("Student Average Marks")
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.legend()
plt.grid(alpha=0.3)
plt.show()


# ## 7. Performance Measurement
# 
# Use the Jupyter magic command %timeit to measure
# the execution time of a Pandas operation.

# In[12]:


import timeit

execution_time = timeit.timeit(
    lambda: cleaned_df.groupby("department")["salary"].mean(),
    number=1000
)

print("Average execution time:", execution_time / 1000, "seconds")


# ## 8. Key Findings
# 
# - IT has the highest employee headcount of 3.
# - Finance has the highest average salary of INR 90,000.
# - Sales has the lowest average salary of INR 47,000.
# - Marketing has no employees.
# - Two missing salaries and one duplicate row were handled successfully.
# 
# ## Conclusion
# 
# The employee dataset was explored, cleaned, aggregated,
# merged and visualized successfully using Python data
# analysis libraries.
