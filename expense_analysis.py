
import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"

# Load expenses from CSV file
def load_expenses():
    expenses = []

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                expenses.append({
                    "date": row["date"],
                    "category": row["category"],
                    "amount": float(row["amount"])
                })

    return expenses


# Save expenses to CSV file
def save_expenses(expenses):
    with open(FILE_NAME, "w", newline="") as file:
        fieldnames = ["date", "category", "amount"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(expenses)


# Add a new expense
def add_expense(expenses):
    date = input("Enter date (YYYY-MM-DD): ")
    
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format!")
        return

    category = input("Enter category: ").strip()

    if not category:
        print("Category cannot be empty!")
        return

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

    except ValueError:
        print("Please enter a valid amount!")
        return

    expense = {
        "date": date,
        "category": category,
        "amount": amount
    }

    expenses.append(expense)
    save_expenses(expenses)

    print("Expense added successfully!")


# Display all expenses
def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded.")
        return

    print("\n----- ALL EXPENSES -----")

    for expense in expenses:
        print(
            "Date:", expense["date"],
            "| Category:", expense["category"],
            "| Amount: Rs.", expense["amount"]
        )


# Calculate category-wise spending
def category_summary(expenses):
    if not expenses:
        print("No expenses available.")
        return

    totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        totals[category] = totals.get(category, 0) + amount

    print("\n----- CATEGORY SUMMARY -----")

    for category, total in totals.items():
        print(category, ": Rs.", round(total, 2))


# Main application
expenses = load_expenses()

while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Category-wise Summary")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        add_expense(expenses)

    elif choice == "2":
        view_expenses(expenses)

    elif choice == "3":
        category_summary(expenses)

    elif choice == "4":
        save_expenses(expenses)
        print("Expenses saved successfully!")
        print("Thank you for using Expense Tracker.")
        break

    else:
        print("Invalid choice! Please select 1 to 4.")
