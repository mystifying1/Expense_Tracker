
from datetime import datetime 
import json
expenses = []

def save_expenses():
    try:
        with open("expenses.json", "w") as file:
            json.dump(expenses, file, indent=4)
    except Exception as e:
        print(f"Error saving expenses: {e}")

def load_expenses():
    global expenses
    try:
        with open("expenses.json", "r") as file:
            expenses = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        expenses = []


def add_expense():
    try:
        amount = float(input("Enter amount: "))

    except ValueError:
        print("Invalid input for amount. Please enter a number.") 
        return  

    description = input("Enter description: ")
    date = datetime.now().strftime("%Y-%m-%d")

    expense = {
            
        "id": expenses[-1]["id"] + 1 if expenses else 1,
        "amount": amount,
        "description": description,
        "date": date
        }
    expenses.append(expense)
    save_expenses()
    print(f"Expense added: {amount}, {description}, {date}")
    



def view_expenses():
     
    if not expenses:
        print("No expenses to show.")
        return

    for expense in expenses:
        print("-" * 50)
        print(f"ID: {expense['id']}")
        print(f"Amount: ₹{expense['amount']}")
        print(f"Description: {expense['description']}")
        print(f"Date: {expense['date']}")
        print("-" * 50)

def delete_expense():
    try:
        expense_id = int(input("Enter the ID of the expense to delete: "))
        for expense in expenses:
            if expense["id"] == expense_id:
                expenses.remove(expense)
                save_expenses()
                print(f"Expense with ID {expense_id} has been deleted.")
                return
    except ValueError:
        print("not a valid ID")

    print(f"No expense found with ID {expense_id}.")
    


def update_expense():
    try:
        expense_id = int(input("Enter the ID of the expense to update: "))

        for expense in expenses:
            if expense["id"] == expense_id:
                new_amount = float(input("Enter new amount: "))
                new_description = input("Enter new description: ")
                expense["amount"] = new_amount
                expense["description"] = new_description
                save_expenses()

                print(f"Expense with ID {expense_id} has been updated.")
                return
            
        print("Expense not found.")  

    except ValueError:
        print("Not a valid ID")

    

def summary():
    total_expenses = sum(expense["amount"] for expense in expenses)
    print(f"Total Expenses: {total_expenses}")

    try:
        print("For monthly summary, please enter the month (1-12):")

        if month < 1 or month > 12:
            print("Invalid month input. Please enter a number between 1 and 12.")
            return
           
        month = int(input())
        monthly_expenses = sum(expense["amount"] for expense in expenses if datetime.strptime(expense["date"], "%Y-%m-%d").month == month)
        print(f"Total Expenses for month {month}: {monthly_expenses}")
    except ValueError:
        print("Invalid month input. Please enter a number between 1 and 12.")

    count = len(expenses)
    print(f"Total number of expenses: {count}")   


load_expenses()
while True:
    
    print("welcome to Expense Tracker")
    print("Choose an option:")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Delete Expense")
    print("4. Update Expense")
    print("5. Summary of Expenses")
    print("6. Exit")

    choice = input("Enter your choice:")

    if choice == "1":
        print("You selected to add an expense.")
        add_expense()


    elif choice == "2":
        print("You selected to view expenses.")
        view_expenses()

    elif choice == "3":
        print("You selected to delete an expense.")
        delete_expense()

    elif choice == "4":
        print("You selected to update an expense.")
        update_expense()

    elif choice == "5":
        print("You selected to view the summary of expenses.")
        summary()

    elif choice == "6":
        print("Exiting the application. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")




    