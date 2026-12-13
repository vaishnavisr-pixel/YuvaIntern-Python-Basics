import csv
from collections import defaultdict

expenses = []

# Read expenses from the CSV file
with open("expenses.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        expenses.append({
            "date": row["date"],
            "category": row["category"],
            "amount": float(row["amount"])
        })

# Calculate total spending
total_spending = sum(expense["amount"] for expense in expenses)

# Calculate category-wise spending
category_totals = defaultdict(float)

for expense in expenses:
    category_totals[expense["category"]] += expense["amount"]

# Find the highest spending category
highest_category = max(category_totals, key=category_totals.get)

# Calculate average spending per day
unique_days = set(expense["date"] for expense in expenses)

average_per_day = total_spending / len(unique_days)

# Display results
print("===== EXPENSE ANALYSIS =====")
print("Total Spending: Rs.", round(total_spending, 2))

print("\nCategory-wise Spending:")
for category, amount in category_totals.items():
    print(category, ": Rs.", round(amount, 2))

print("\nHighest Spending Category:")
print(highest_category, ": Rs.", round(category_totals[highest_category], 2))

print("\nAverage Spending Per Day: Rs.", round(average_per_day, 2))
