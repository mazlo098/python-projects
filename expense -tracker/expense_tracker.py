import csv
import os

FILENAME = "expenses.csv"

# Create file if it does not exist
if not os.path.exists(FILENAME):
    with open(FILENAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Amount", "Category"])

def add_expense():
    amount = float(input("Enter expense amount: "))
    category = input("Enter category (Food, Transport, etc.): ")

    with open(FILENAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([amount, category])

    print("Expense added successfully!\n")

def view_expenses():
    with open(FILENAME, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)
    print()

def total_expenses():
    total = 0
    with open(FILENAME, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            total += float(row["Amount"])

    print(f"Total Expenses: {total}\n")

def category_summary():
    summary = {}

    with open(FILENAME, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            category = row["Category"]
            amount = float(row["Amount"])
            summary[category] = summary.get(category, 0) + amount

    print("Category Summary:")
    for category, amount in summary.items():
        print(f"{category}: {amount}")
    print()

def main():
    while True:
        print("==== Expense Tracker ====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expenses")
        print("4. Category Summary")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expenses()
        elif choice == "4":
            category_summary()
        elif choice == "5":
            print("Exiting program...")
            break
        else:
            print("Invalid choice.\n")

if __name__ == "__main__":
    main()