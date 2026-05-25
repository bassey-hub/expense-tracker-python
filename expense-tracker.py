import json
import os

# Constant for our database file
FILE_NAME = 'expenses.json'

# Requirement 1: Initialize JSON if it doesn't exist.
def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, 'w') as file:
            json.dump([], file) 

def load_expenses():
    with open(FILE_NAME, 'r') as file:
        return json.load(file)

def save_expenses(expenses):
    with open(FILE_NAME, 'w') as file:
        json.dump(expenses, file, indent=4) 

# Add Expense
def add_expense():
    item = input("\n> Enter the expense description (e.g., Coffee): ").strip()
    
    try:
        amount = float(input(f"> Enter the amount for '{item}': N"))
    except ValueError:
        print("> Invalid amount. Please enter a valid number.")
        return

    expenses = load_expenses()

    new_expense = {"item": item, "amount": amount}
    expenses.append(new_expense)
    
    save_expenses(expenses)
    print(f"> Success! Added '{item}' for N{amount:.2f}.")

# View Expenses
def view_expenses():
    expenses = load_expenses()
    
    if not expenses:
        print("\n> No expenses recorded yet.")
        return

    print("\n> Your Expenses:")
    total = 0
    
    for i, exp in enumerate(expenses, start=1):
        print(f"{i}. {exp['item']}: N{exp['amount']:.2f}")
        total += exp['amount']
        
    print("---------------------")
    print(f"> Total Spent: N{total:.2f}")


def main():
    initialize_file()
    
    while True:
        print("\n> Expense Tracker CLI - What would you like to do?")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Exit")
        
        choice = input("Choose an option (1-3): ").strip()
        
        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            print("\n> Goodbye! Thanks for tracking your spending.")
            break
        else:
            print("\n> Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()