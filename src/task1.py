def bonus(salary, rate=0.1, *extras, **options):
    result = salary * rate + sum(extras)

    if "cap" in options:
        result = min(result, options["cap"])

    return result

print("----- Bonus Calculation -----")

print("Default bonus:", bonus(50000))
print("Bonus with extras:", bonus(50000, 0.1, 1000, 500))
print("Capped bonus:", bonus(50000, 0.1, 1000, cap=5500))

class InvalidSalaryError(Exception):
    pass


class Employee:

    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")

        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Name: {self.name}, Salary: {self.salary}"


class Manager(Employee):

    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return f"{super().get_details()}, Team Size: {self.team_size}"


print("\n----- Employee and Manager -----")

employee = Employee("Arun", 30000)
manager = Manager("Divya", 75000, 5)

print(employee.get_details())
print("Annual Salary:", employee.annual_salary())

print(manager.get_details())
print("Annual Salary:", manager.annual_salary())


import csv
from pathlib import Path

file_path = Path(__file__).resolve().parent.parent / "data" / "employees.csv"

employees = []

with open(file_path, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["id"] = int(row["id"])
        row["salary"] = int(row["salary"])
        employees.append(row)

print("\n----- Employee Data -----")
print("Total employees:", len(employees))

for emp in employees:
    print(emp)


print("\n----- Employee Analysis -----")

# List comprehension: salary above 50000
high_earners = [
    emp["name"] for emp in employees
    if emp["salary"] > 50000
]

print("Above 50000:", high_earners)


# Map and lambda: 10% salary raise
raised_salaries = list(map(
    lambda emp: (emp["name"], round(emp["salary"] * 1.1, 2)),
    employees
))

print("\nSalary after 10% raise:")

for name, salary in raised_salaries:
    print(f"{name}: {salary:.2f}")


# Filter: Chennai employees
chennai_employees = list(filter(
    lambda emp: emp["city"] == "Chennai",
    employees
))

chennai_names = [emp["name"] for emp in chennai_employees]

print("\nChennai:", chennai_names)


print("\n----- Loop Demonstration -----")

# Temporary record to demonstrate continue
loop_employees = [
    {"name": "Test Employee", "salary": 0}
] + employees

for emp in loop_employees:

    if emp["salary"] == 0:
        print("Skipping employee with zero salary")
        continue

    print(f"{emp['name']}: {emp['salary']}")

    if emp["salary"] > 85000:
        print("Salary above 85000 found. Stopping loop.")
        break


print("\n----- Exception Handling -----")

try:
    invalid_employee = Employee("Test", -500)

except InvalidSalaryError as error:
    print("Error:", error)

finally:
    print("Transaction finished")