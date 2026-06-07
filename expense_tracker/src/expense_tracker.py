import os
import json

DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data')
DATA_FILE = os.path.join(DATA_DIR, 'expenses.json')

if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

def load_expenses():
    """Loads expenses from the JSON file."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, 'r') as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []

def save_expenses(expenses):
    """Saves expenses back to the JSON file."""
    with open(DATA_FILE, 'w') as file:
        json.dump(expenses, file, indent=4)

def add_expense(expenses):
    """Feature 1: Adds a brand new expense entry."""
    print("\n--- Add Expense ---")
    title = input("Enter expense name/title: ").strip()
    try:
        amount = float(input("Enter amount: "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
        
        expense = {
            "id": len(expenses) + 1,
            "title": title,
            "amount": amount
        }
        expenses.append(expense)
        save_expenses(expenses)
        print(f"Successfully added '{title}' (${amount})!")
    except ValueError:
        print("Invalid input! Amount must be a valid number.")

def view_expenses(expenses):
    """Feature 2: Displays all recorded expenses."""
    print("\n--- View Expenses ---")
    if not expenses:
        print("No expenses recorded yet.")
        return
    
    print(f"{'ID':<5} | {'Title':<20} | {'Amount':<10}")
    print("-" * 42)
    for exp in expenses:
        print(f"{exp['id']:<5} | {exp['title']:<20} | ${exp['amount']:<10.2f}")

def delete_expense(expenses):
    """Feature 3: Removes an expense by its ID."""
    print("\n--- Delete Expense ---")
    view_expenses(expenses)
    if not expenses:
        return
        
    try:
        exp_id = int(input("\nEnter the ID of the expense to delete: "))
        target = next((index for index, exp in enumerate(expenses) if exp['id'] == exp_id), None)
        
        if target is not None:
            removed = expenses.pop(target)
            for idx, exp in enumerate(expenses):
                exp['id'] = idx + 1
            save_expenses(expenses)
            print(f"Deleted '{removed['title']}' successfully.")
        else:
            print("Expense ID not found.")
    except ValueError:
        print("Please enter a valid numeric ID.")

def show_total_spending(expenses):
    """Feature 4: Computes and shows aggregate spending."""
    print("\n--- Total Spending ---")
    total = sum(exp['amount'] for exp in expenses)
    print(f"Your total accumulated spending is: ${total:.2f}")

def main():
    expenses = load_expenses()
    
    while True:
        print("\n===== EXPENSE TRACKER MENU =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Delete Expense")
        print("4. Total Spending")
        print("5. Exit")
        
        choice = input("Select an option (1-5): ").strip()
        
        if choice == '1':
            add_expense(expenses)
        elif choice == '2':
            view_expenses(expenses)
        elif choice == '3':
            delete_expense(expenses)
        elif choice == '4':
            show_total_spending(expenses)
        elif choice == '5':
            print("Exiting application. Goodbye!")
            break
        else:
            print("Invalid choice! Please select an option between 1 and 5.")

if __name__ == "__main__":
    main()
