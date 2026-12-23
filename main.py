from models import Expense
from storage import load_expenses, save_expenses


expenses = load_expenses()

while True:
    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. Show Expenses & Total")
    print("3. Save & Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        try:
            title = input("Enter expense title: ")
            amount = float(input("Enter expense amount: "))

            expense = Expense(title, amount)
            expenses.append(expense.to_dict())

            print("Expense added successfully!")

        except ValueError:
            print("Invalid amount! Please enter a positive number.")
 
    elif choice == "2":
        if len(expenses) == 0:
            print("No expenses found.")
        else:
            total = 0
 
            print("\n===== Expenses =====")
 
            for item in expenses:
                expense = Expense(item["title"], item["amount"])
                print(expense)
                total += expense.amount
 
            print("Total:", total, "EGP")
 
    elif choice == "3":
        save_expenses(expenses)
        print("Expenses saved successfully!")
        print("Goodbye!")
        break
 
    else:
        print("Invalid choice! Please try again.")

