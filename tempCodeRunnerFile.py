
import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"


# Add a new expense
def add_expense():
    print("\n===== ADD EXPENSE =====")

    date_input = input("Enter date (YYYY-MM-DD), or press Enter for today: ").strip()

    if date_input == "":
        expense_date = datetime.today().strftime("%Y-%m-%d")
    else:
        try:
            expense_date = datetime.strptime(
                date_input, "%Y-%m-%d"
            ).strftime("%Y-%m-%d")
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD.")
            return

    category = input("Enter category (Food, Travel, Shopping, etc.): ").strip()
    description = input("Enter expense description: ").strip()

    if not category or not description:
        print("Category and description cannot be empty.")
        return

    try:
        amount = float(input("Enter amount: ₹"))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    file_exists = os.path.exists(FILE_NAME) and os.path.getsize(FILE_NAME) > 0

    with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["Date", "Category", "Description", "Amount"])

        writer.writerow([expense_date, category, description, amount])

    print("Expense added successfully!")


# View all expenses
def view_expenses():
    print("\n===== ALL EXPENSES =====")

    if not os.path.exists(FILE_NAME):
        print("No expenses recorded yet.")
        return

    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for expense in reader:
            try:
                amount = float(expense["Amount"])

                print(
                    f"Date: {expense['Date']} | "
                    f"Category: {expense['Category']} | "
                    f"Description: {expense['Description']} | "
                    f"Amount: ₹{amount:.2f}"
                )

            except (ValueError, TypeError):
                print("Invalid amount found in CSV:", expense["Amount"])

# Filter expenses by category
def filter_expenses():
    print("\n===== FILTER EXPENSES =====")

    category = input("Enter category to search: ").strip()

    if not category:
        print("Please enter a category.")
        return

    if not os.path.exists(FILE_NAME):
        print("No expense records found.")
        return

    found = False

    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for expense in reader:
            if expense["Category"].lower() == category.lower():
                print(
                    f"Date: {expense['Date']} | "
                    f"Description: {expense['Description']} | "
                    f"Amount: ₹{float(expense['Amount']):.2f}"
                )
                found = True

    if not found:
        print("No expenses found in this category.")


# Display category-wise summary
def category_summary():
    print("\n===== CATEGORY SUMMARY =====")

    if not os.path.exists(FILE_NAME):
        print("No expense records found.")
        return

    summary = {}

    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for expense in reader:
            category = expense["Category"].strip().title()
            amount = float(expense["Amount"])

            summary[category] = summary.get(category, 0) + amount

    if not summary:
        print("No expenses recorded yet.")
        return

    grand_total = 0

    for category, total in summary.items():
        print(f"{category}: ₹{total:.2f}")
        grand_total += total

    print("----------------------------")
    print(f"Total Expenses: ₹{grand_total:.2f}")


# Main menu
def main():
    while True:
        print("\n================================")
        print("       PERSONAL EXPENSE TRACKER")
        print("================================")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter by Category")
        print("4. Category-wise Summary")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            filter_expenses()
        elif choice == "4":
            category_summary()
        elif choice == "5":
            print("Thank you for using Personal Expense Tracker!")
            break
        else:
            print("Invalid choice. Please select 1 to 5.")


if __name__ == "__main__":
    main()
