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

import os
from dotenv import load_dotenv

print("\n----- Environment Variables -----")

# Load environment variables from .env
env_path = DATA_DIR.parent / ".env"
load_dotenv(env_path)

# Retrieve API key
api_key = os.getenv("API_KEY")

if api_key:
    print("API key loaded successfully")
else:
    print("API key not found")


import requests

print("\n----- REST API -----")

API_URL = "https://jsonplaceholder.typicode.com/users"

users = []

try:
    # Send GET request with a 5-second timeout
    response = requests.get(API_URL, timeout=5)

    # Check for HTTP errors
    response.raise_for_status()

    # Convert JSON response into Python data
    users = response.json()

    print("Status code:", response.status_code)
    print("Total users:", len(users))

    # Display first three users
    for user in users[:3]:
        print(f"{user['id']} - {user['name']} - {user['email']}")

except requests.exceptions.Timeout:
    print("Error: Request timed out")

except requests.exceptions.ConnectionError:
    print("Error: Unable to connect to API")

except requests.exceptions.RequestException as error:
    print("API Error:", error)

print("\n----- 404 Error Handling -----")

try:
    response = requests.get(
        f"{API_URL}/9999",
        timeout=5
    )

    if response.status_code == 404:
        print("/users/9999 -> 404 Not found")
    else:
        response.raise_for_status()
        print(response.json())

except requests.exceptions.Timeout:
    print("Error: Request timed out")

except requests.exceptions.ConnectionError:
    print("Error: Unable to connect to API")

except requests.exceptions.RequestException as error:
    print("API Error:", error)



print("\n----- Nested JSON Parsing -----")

if users:
    parsed_users = []

    for user in users:
        user_details = {
            "id": user.get("id"),
            "name": user.get("name"),
            "email": user.get("email"),
            "city": user.get("address", {}).get("city", "Unknown"),
            "company": user.get("company", {}).get("name", "Unknown")
        }

        parsed_users.append(user_details)

    # Save parsed user details to JSON
    users_path = DATA_DIR / "users.json"

    with open(users_path, "w", encoding="utf-8") as file:
        json.dump(parsed_users, file, indent=4)

    # Display first three parsed users
    for user in parsed_users[:3]:
        print(f"{user['name']} - {user['city']} - {user['company']}")

    print(f"Total users saved: {len(parsed_users)}")
    print("users.json created successfully")

else:
    print("No user data available to save")