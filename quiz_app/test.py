import tkinter as tk
from tkinter import ttk

def show_choices():
    print("Set 1 selected:", choice1.get())
    print("Set 2 selected:", choice2.get())

root = tk.Tk()
root.title("Multiple Radio Button Sets")
style = ttk.Style()
style.theme_use('clam')

# Set 1
choice1 = tk.StringVar(value="")  # variable for first set
ttk.Label(root, text="Question 1:").pack(anchor='w')
for option in ["A", "B", "C"]:
    ttk.Radiobutton(root, text=option, value=option, variable=choice1).pack(anchor='w')

# Set 2
choice2 = tk.StringVar(value="")  # variable for second set
ttk.Label(root, text="Question 2:").pack(anchor='w', pady=(10,0))
for option in ["X", "Y", "Z"]:
    ttk.Radiobutton(root, text=option, value=option, variable=choice2).pack(anchor='w')

# Button to see selections
ttk.Button(root, text="Submit", command=show_choices).pack(pady=10)

root.mainloop()
