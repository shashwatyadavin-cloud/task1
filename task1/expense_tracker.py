"""Record and review expenses stored in a CSV file."""

import csv
from datetime import date
from pathlib import Path


CSV_PATH = Path(__file__).with_name("expenses.csv")
FIELDNAMES = ["date", "category", "description", "amount"]


def add_expense(file_path=CSV_PATH):
    category = input("Category (for example, food): ").strip()
    description = input("Description: ").strip()

    while True:
        date_text = input(f"Date (YYYY-MM-DD, blank for {date.today()}): ").strip()
        if not date_text:
            expense_date = date.today().isoformat()
            break
        try:
            expense_date = date.fromisoformat(date_text).isoformat()
            break
        except ValueError:
            print("Enter a valid date in YYYY-MM-DD format.")

    while True:
        amount_text = input("Amount: ").strip()
        try:
            amount = float(amount_text)
        except ValueError:
            print("Enter a valid amount.")
            continue
        if amount <= 0:
            print("The amount must be greater than zero.")
            continue
        break

    file_exists = file_path.exists()
    with file_path.open("a", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=FIELDNAMES)
        if not file_exists or file_path.stat().st_size == 0:
            writer.writeheader()
        writer.writerow(
            {
                "date": expense_date,
                "category": category,
                "description": description,
                "amount": f"{amount:.2f}",
            }
        )
    print(f"Expense saved to {file_path}.")


def show_expenses(file_path=CSV_PATH):
    if not file_path.exists() or file_path.stat().st_size == 0:
        print("No expenses have been recorded yet.")
        return

    totals_by_category = {}
    with file_path.open("r", newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        print("\nDate       | Category     | Description              | Amount")
        print("-" * 68)
        for row in reader:
            amount = float(row["amount"])
            print(
                f"{row['date']:<10} | {row['category']:<12} | "
                f"{row['description']:<24} | {amount:.2f}"
            )
            category = row["category"]
            totals_by_category[category] = totals_by_category.get(category, 0) + amount

    print("\nTotals by category:")
    for category, total in sorted(totals_by_category.items()):
        print(f"{category}: {total:.2f}")


def main():
    while True:
        print("\nPersonal Expense Tracker")
        print("1. Add an expense")
        print("2. View expenses")
        print("3. Quit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            show_expenses()
        elif choice == "3":
            break
        else:
            print("Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()
