expenses = []

while True:
    print("\n--- Expense Tracker ---")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        name = input("Enter expense name: ")
        amount = float(input("Enter amount: "))

        expense = {
            "name": name,
            "amount": amount
        }

        expenses.append(expense)

        print("Expense added successfully!")

    elif choice == '2':
        if len(expenses) == 0:
            print("No expenses found.")
        else:
            print("\nExpenses List:")
            for expense in expenses:
                print(expense["name"], "- ₹", expense["amount"])

    elif choice == '3':
        total = 0

        for expense in expenses:
            total += expense["amount"]

        print("\nTotal Expense: ₹", total)

    elif choice == '4':
        print("Exiting program...")
        break

    else:
        print("Invalid choice.")