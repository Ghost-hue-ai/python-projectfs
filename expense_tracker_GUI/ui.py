import tkinter as tk
import logic as lg # <--- custom logic module
from tkinter import ttk


root = tk.Tk()
root.title("my_expense_tracket")


frame = ttk.Frame(root , padding= 10)
frame.grid()


def show_result(result):
  tree.delete(*tree.get_children())
  for expense in result:
      exp = next(iter(expense.values()))
      tree.insert(
          "",
          "end",
          values=(
              exp["id"],
              exp["amount"],
              exp["category"],
              exp["description"],
              exp["created_At"]
          )
      )


def filter_expenses(category):
  expenses = lg.get_expense(category)
  show_result(expenses)


#live variable
expenses = []
amount = tk.IntVar()
category = tk.StringVar()
description = tk.StringVar()
searchQuery = tk.StringVar()


## widgets for adding expense
expense_amount_label = ttk.Label(frame , text="Expense_amount : ").grid(row= 0 ,column = 0)
expense_amount_entry = ttk.Entry(frame,textvariable=amount).grid(row = 0 , column = 2)

expense_category_label = ttk.Label(frame , text="Expense_Category : ").grid(row= 2 ,column = 0)
expense_category_entry = ttk.Entry(frame,textvariable=category).grid(row = 2 , column = 2)

expense_description_label = ttk.Label(frame , text="Expense_Description : ").grid(row= 3 ,column = 0)
expense_description_entry = ttk.Entry(frame, textvariable=description ).grid(row = 3 , column = 2)

#add button
expense_button = ttk.Button(frame , text= "Add",command= lambda : lg.add_expenses(amount.get(),category.get(),description.get()) ).grid(row = 4 , column = 1 ,pady=10)

## widget for searching expense
search_label = ttk.Label(frame , text = "Search an expense by category : ").grid(row = 5, column = 0 )
search_entry = ttk.Entry(frame,textvariable=searchQuery).grid(row = 5 , column = 2 , pady=10)
search_button = ttk.Button(frame , text= "Search", command= lambda : filter_expenses(searchQuery.get()) ).grid(row = 6 , column = 1 ,pady=10)

## widget for getting total expense
total_label = ttk.Label(frame , text = "Get total expense").grid(row = 7 , column = 0)
total_button = ttk.Button(frame , text = "Get Total", command = lambda : lg.get_total_expense()).grid(row = 8 , column =1 , pady=10 )



tree = ttk.Treeview(
  frame ,
  columns = ("id", "amount", "category", "description","created_At"),
  show = "headings")
tree.heading("id", text="ID")
tree.heading("amount", text="Amount")
tree.heading("category", text="Category")
tree.heading("description", text="Description")
tree.heading("created_At", text="created_At")


tree.column("id", width=50, anchor="center")
tree.column("amount", width=100, anchor="e")
tree.column("category", width=120)
tree.column("description", width=200)

tree.grid(row=7, column=0, sticky="nsew")
frame.grid_rowconfigure(0, weight=1)
frame.grid_columnconfigure(0, weight=1)

def test():
  print("amount : ", amount.get())
  print("category : ", category.get())
  print("description : ", description.get())

test_button = ttk.Button(frame , text="test",  command = test)
test_button.grid(row = 10 , column=5 )














