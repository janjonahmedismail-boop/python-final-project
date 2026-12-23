import json


def load_expenses(filename="expenses.json"):
    try:
        with open(filename, "r") as file:
            expenses = json.load(file)
            return expenses
    except FileNotFoundError:
        return []


def save_expenses(expenses, filename="expenses.json"):
    expenses = [e.to_dict() if hasattr(e, "to_dict) else e for e in expenses]
    with open(filename, "w") as file:
        json.dump(expenses, file, indent=2)
