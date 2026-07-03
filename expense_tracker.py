# =====================================
# Personal Expense Tracker
# =====================================

expenses = []
next_id = 1


def add_expense():
    global next_id

    print("\n=== Add New Expense ===")

    description = input("Description: ").strip()

    while True:
        try:
            amount = float(input("Amount: "))
            if amount <= 0:
                print("Amount must be greater than 0.")
                continue
            break
        except ValueError:
            print("Please enter a valid amount.")

    categories = [
        "Food",
        "Transport",
        "Shopping",
        "Bills",
        "Other"
    ]

    print("\nCategories:")
    for index, category in enumerate(categories, start=1):
        print(f"{index}. {category}")

    while True:
        try:
            choice = int(input("Select Category: "))
            if 1 <= choice <= len(categories):
                category = categories[choice - 1]
                break
            print("Invalid category.")
        except ValueError:
            print("Enter a number.")

    expense = {
        "id": next_id,
        "description": description,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)

    print("\nExpense Added Successfully!")

    next_id += 1


def view_expenses():
    if not expenses:
        print("\nNo expenses available.")
        return

    print("\n===== ALL EXPENSES =====")

    print(f"{'ID':<5}{'DESCRIPTION':<20}{'CATEGORY':<15}{'AMOUNT'}")
    print("-" * 55)

    total = 0

    for expense in expenses:
        print(
            f"{expense['id']:<5}"
            f"{expense['description']:<20}"
            f"{expense['category']:<15}"
            f"{expense['amount']:.2f}"
        )

        total += expense["amount"]

    print("-" * 55)
    print(f"TOTAL = {total:.2f}")


def category_summary():
    if not expenses:
        print("\nNo expenses found.")
        return

    summary = {}

    for expense in expenses:
        category = expense["category"]

        if category not in summary:
            summary[category] = 0

        summary[category] += expense["amount"]

    grand_total = sum(summary.values())

    print("\n===== CATEGORY SUMMARY =====")

    for category, amount in summary.items():
        percentage = (amount / grand_total) * 100

        print(
            f"{category:<15}"
            f"PKR {amount:.2f}"
            f" ({percentage:.1f}%)"
        )


def filter_by_category():
    if not expenses:
        print("\nNo expenses found.")
        return

    search_category = input(
        "Enter Category Name: "
    ).strip().title()

    found = False
    total = 0

    print("\n===== FILTER RESULTS =====")

    for expense in expenses:

        if expense["category"].lower() == search_category.lower():

            print(
                f"ID: {expense['id']} | "
                f"{expense['description']} | "
                f"PKR {expense['amount']:.2f}"
            )

            total += expense["amount"]
            found = True

    if found:
        print(f"\nCategory Total: PKR {total:.2f}")
    else:
        print("No matching expenses found.")


def delete_expense():
    if not expenses:
        print("\nNo expenses available.")
        return

    view_expenses()

    try:
        delete_id = int(
            input("\nEnter Expense ID to Delete: ")
        )
    except ValueError:
        print("Invalid ID.")
        return

    for expense in expenses:

        if expense["id"] == delete_id:

            confirm = input(
                "Confirm Delete (y/n): "
            ).lower()

            if confirm == "y":
                expenses.remove(expense)
                print("Expense Deleted.")
            else:
                print("Deletion Cancelled.")

            return

    print("Expense ID not found.")


def save_expenses():
    with open("expenses.txt", "w") as file:

        for expense in expenses:

            file.write(
                f"{expense['id']},"
                f"{expense['description']},"
                f"{expense['amount']},"
                f"{expense['category']}\n"
            )

    print("Expenses Saved Successfully.")


def load_expenses():
    global next_id

    try:
        with open("expenses.txt", "r") as file:

            for line in file:

                data = line.strip().split(",")

                expense = {
                    "id": int(data[0]),
                    "description": data[1],
                    "amount": float(data[2]),
                    "category": data[3]
                }

                expenses.append(expense)

                next_id = max(next_id, expense["id"] + 1)

    except FileNotFoundError:
        pass


def show_menu():
    print("\n" + "=" * 40)
    print("      PERSONAL EXPENSE TRACKER")
    print("=" * 40)
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Category Summary")
    print("4. Filter By Category")
    print("5. Delete Expense")
    print("6. Save Expenses")
    print("7. Save And Exit")
    print("=" * 40)


def main():

    load_expenses()

    while True:

        show_menu()

        choice = input("Enter Choice: ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            category_summary()

        elif choice == "4":
            filter_by_category()

        elif choice == "5":
            delete_expense()

        elif choice == "6":
            save_expenses()

        elif choice == "7":
            save_expenses()
            print("\nThank You For Using Expense Tracker!")
            break

        else:
            print("Invalid Choice. Try Again.")


if __name__ == "__main__":
    main()
