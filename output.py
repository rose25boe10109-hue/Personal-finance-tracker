import csv
import os
from datetime import datetime

# --- Configuration ---
FILE_NAME = 'transactions.csv'
FIELDNAMES = ['Type', 'Amount', 'Category', 'Date']
TRANSACTIONS = [] # Global list to hold data from the CSV

# --- 1. Data Persistence (CRUD - Load) ---

def load_transactions():
    """Loads all transactions from the CSV file into the global list."""
    global TRANSACTIONS
    TRANSACTIONS = []
    
    # Check if the file exists and is not empty
    if not os.path.exists(FILE_NAME) or os.stat(FILE_NAME).st_size == 0:
        return

    try:
        with open(FILE_NAME, mode='r', newline='') as file:
            reader = csv.DictReader(file)
            for row in reader:
                # Convert the amount back to a float for calculations
                try:
                    row['Amount'] = float(row['Amount'])
                    TRANSACTIONS.append(row)
                except ValueError:
                    print(f"Warning: Skipping corrupted row with invalid amount: {row}")

    except Exception as e:
        print(f"Error loading transactions: {e}")

# --- 2. Data Persistence (CRUD - Save) ---

def save_transactions():
    """Saves the current global list of transactions back to the CSV file."""
    try:
        # Create file if it doesn't exist, otherwise overwrite ('w' mode)
        with open(FILE_NAME, mode='w', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            
            # Write header only if the file was just created/is empty
            writer.writeheader()
            
            # Write all transactions
            for t in TRANSACTIONS:
                # Ensure we pass a dictionary for DictWriter
                writer.writerow(t) 
        
        print(f"\n✅ Data saved successfully to {FILE_NAME}.")

    except Exception as e:
        print(f"❌ Error saving transactions: {e}")

# --- 3. Functional Module: Add Transaction (CRUD - Create) ---

def add_transaction(transaction_type):
    """Prompts user for transaction details and adds it to the list."""
    print(f"\n--- ADD {transaction_type.upper()} ---")
    
    # Get and validate amount
    while True:
        try:
            amount = float(input(f"Enter {transaction_type} amount: $"))
            if amount <= 0:
                print("Amount must be positive.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a number.")
            
    category = input("Enter category/source (e.g., Food, Salary): ").strip()
    
    # Create the new transaction dictionary
    new_transaction = {
        'Type': transaction_type,
        'Amount': amount,
        'Category': category.title(), # Title case for clean reporting
        'Date': datetime.now().strftime("%Y-%m-%d")
    }
    
    TRANSACTIONS.append(new_transaction)
    print(f"✅ {transaction_type.capitalize()} of ${amount:,.2f} added.")

# --- 4. Functional Module: Reporting/Analytics (CRUD - Read) ---

def view_summary():
    """Calculates and prints the current financial summary."""
    if not TRANSACTIONS:
        print("\n📝 No transactions recorded yet. Add some first!")
        return
        
    total_income = sum(t['Amount'] for t in TRANSACTIONS if t['Type'] == 'income')
    total_expense = sum(t['Amount'] for t in TRANSACTIONS if t['Type'] == 'expense')
    current_balance = total_income - total_expense
    
    print("\n" + "="*40)
    print(" FINANCIAL SUMMARY ".center(40, '='))
    print(f"💰 Total Income:  ${total_income:,.2f}")
    print(f"📉 Total Expense: ${total_expense:,.2f}")
    print("-" * 40)
    print(f"💵 Current Balance: ${current_balance:,.2f}")
    print("="*40 + "\n")

    # Bonus Analytics/Reporting Feature: Expense Breakdown (Alignment to CO4/CO5)
    category_totals = {}
    for t in TRANSACTIONS:
        if t['Type'] == 'expense':
            category = t['Category']
            category_totals[category] = category_totals.get(category, 0) + t['Amount']
            
    if category_totals:
        print("\n--- Expense Breakdown ---")
        for category, total in sorted(category_totals.items(), key=lambda item: item[1], reverse=True):
            print(f"  - {category}: ${total:,.2f}")
    print("-" * 40)

# --- 5. Logical Workflow: Main Menu Loop ---

def main():
    """The main entry point and user interface loop."""
    load_transactions() # Load data on startup
    
    while True:
        print("\n" + "="*20)
        print("PERSONAL FINANCE TRACKER")
        print("="*20)
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Summary & Breakdown")
        print("4. Exit and Save")
        
        choice = input("Enter your choice (1-4): ")
        
        if choice == '1':
            add_transaction('income')
        elif choice == '2':
            add_transaction('expense')
        elif choice == '3':
            view_summary()
        elif choice == '4':
            save_transactions()
            print("👋 Program terminated. Goodbye!")
            break
        else:
            print("\n⚠️ Invalid choice. Please enter a number between 1 and 4.")

if __name__ == "__main__":
    main()
