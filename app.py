
from datetime import datetime 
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
            "id": len(expenses) + 1,
            "amount": amount,
            "description": description,
            "date": date
        }
    expenses.append(expense)
    print(f"Expense added: {amount}, {description}, {date}")

def view_expenses():
     
    if not expenses:
        print("No expenses to show.")

    for expense in expenses:
        print("--------------------------------------------------")
        print("ID:", expense["id"])
        print("Amount:", expense["amount"])
        print("Description:", expense["description"])
        print("Date:", expense["date"])

            

def delete_expense():
    expense_id = int(input("Enter the ID of the expense to delete: "))
    for expense in expenses:
        if expense["id"] == expense_id:
            expenses.remove(expense)
            print(f"Expense with ID {expense_id} has been deleted.")
            return
    print(f"No expense found with ID {expense_id}.")


def update_expense():
    expense_id = int(input("Enter the Id of the expense to update: "))
    for expense in expenses:
        if expense["id"] == expense_id:
            new_amount = float(input("Enter new amount: "))
            new_description = input("Enter new description: ")
            expense["amount"] = new_amount
            expense["description"] = new_description
            print(f"Expense with ID {expense_id} has been updated.")
            return

def summary():
    total_expenses = sum(expense["amount"] for expense in expenses)
    print(f"Total Expenses: {total_expenses}")

    print("For monthly summary, please enter the month (1-12):")
    month = int(input())
    monthly_expenses = sum(expense["amount"] for expense in expenses if datetime.strptime(expense["date"], "%Y-%m-%d").month == month)
    print(f"Total Expenses for month {month}: {monthly_expenses}")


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




    