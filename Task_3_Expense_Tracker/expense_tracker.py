
# Personal Expense Tracker

# Store all expenses
expenses = []


# Function to add a new expense
def add_expense():

    category = input("Enter expense category: ")

    try:
        amount = float(input("Enter expense amount: "))

        if amount <= 0:
            print("Please enter a positive amount.")
            return

        expense = {
            "category": category,
            "amount": amount
        }

        expenses.append(expense)

        print("Expense added successfully!")

    except ValueError:
        print("Invalid amount! Please enter a number.")


# Function to view all expenses
def view_expenses():

    if not expenses:
        print("No expenses recorded yet.")
        return

    print("\n------ EXPENSE DETAILS ------")

    for expense in expenses:
        print("Category:", expense["category"])
        print("Amount: Rs.", expense["amount"])
        print("----------------------------")


# Function to calculate total expenses
def calculate_total():

    total = 0

    for expense in expenses:
        total += expense["amount"]

    print("\nTotal Expenses: Rs.", round(total, 2))


# Function to display category-wise expenses
def category_summary():

    if not expenses:
        print("No expenses recorded yet.")
        return

    summary = {}

    for expense in expenses:

        category = expense["category"]
        amount = expense["amount"]

        if category in summary:
            summary[category] += amount
        else:
            summary[category] = amount

    print("\n------ CATEGORY SUMMARY ------")

    for category, amount in summary.items():
        print(category, ": Rs.", round(amount, 2))


# Main program
while True:

    print("\n===== PERSONAL EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total Expenses")
    print("4. Category-wise Summary")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        calculate_total()

    elif choice == "4":
        category_summary()

    elif choice == "5":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice! Please select between 1 and 5.")

