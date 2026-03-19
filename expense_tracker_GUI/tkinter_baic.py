import tkinter as tk
from tkinter import ttk
from tkinter import messagebox


root = tk.Tk()# this is the main thing , the window , the parent of all widget ,the thing that talks to the os 
root.title("Expense tracker")

frame = ttk.Frame(root)
frame.grid(padx=10 , pady=10)
from tkinter import messagebox

# messagebox.showerror("Error", "Invalid amount")
# messagebox.showinfo("Success", "Expense added")
amount = tk.StringVar()





label = ttk.Label(frame , textvariable= amount)
label.grid(row = 0 , column = 0)

entry = ttk.Entry(frame, textvariable=amount)
entry.grid(row = 0 , column = 1)
amount.set("100")


def add_expenses ():
  print(entry.get())

button = tk.Button(frame , text = "Add" , command= add_expenses)
button.grid(row = 0 , column=  4)

#Widgets(Ui elements)
# label -> Text
# entry -> input fiels
# buttons -> buttons

#widget must have a parent , Does noting until paced on the screnn 

root.mainloop()#keeps the window open , listens for even , calls your functions 