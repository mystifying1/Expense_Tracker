import tkinter as tk
from tkinter import messagebox
from app import load_expenses
from datetime import datetime
from app import expenses, save_expenses, summary, update_expense


#create window
window = tk.Tk()

window.title("Expense Tracker")
window.geometry("500x400")


#create labels
title_label = tk.Label(
    window,
    text = "Manage Your Expenses",
    font = ("Arial", 16)
    )

title_label.pack(pady=10)



amount_label = tk.Label(
    window,
    text = "Enter the amount of the expense"
    )

amount_label.pack()


#create entry fields
amount_entry = tk.Entry(window)
amount_entry.pack()

description_label = tk.Label(
    window,
    text = "Add description of the expense"
    )

description_label.pack()

description_entry = tk.Entry(window)
description_entry.pack()


#create functions
def add_expense():
    try:
        amount = float(amount_entry.get())
        description = description_entry.get()
        
        expense={
            "id": expenses[-1]["id"] + 1 if expenses else 1,
            "amount": amount,
            "description": description,
            "date": datetime.now().strftime("%Y-%m-%d")
        }
        expenses.append(expense)
        save_expenses()

        print(description, amount)
        
        messagebox.showinfo(
            "Expense Added",
            f"Expense of ₹{amount} for '{description}' has been added."
        )

        description_entry.delete(0, tk.END)
        amount_entry.delete(0, tk.END)

    except ValueError:

        messagebox.showerror(
            "Invalid Input", 
            "Please enter a valid amount.")
    

#create buttons
add_button = tk.Button(
        window,
        text = "Add Expense",
        command = add_expense
    )

add_button.pack(pady = 10)
load_expenses()

#mainloop()
window.mainloop()   