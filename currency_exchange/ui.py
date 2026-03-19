import tkinter as tk
from tkinter import ttk

root = tk.Tk()

frame = ttk.Frame(root)
frame.grid()

Options = [
  "IN",
  "Us",
  "Ca",
  "Au"
] 

variable = tk.StringVar()
variable.set(Options[0])

optionBox = tk.OptionMenu(frame,variable,*Options).grid(row = 1 , column=1)



comboBox = ttk.Combobox(frame ,values=Options ,state="readonly")
comboBox.grid(row = 2 , column= 1)
comboBox.current(0)

entry = ttk.Entry(frame)
entry.grid(row = 3, column =1)
button = ttk.Button(frame , text="Show_entry", command=
lambda : print(entry.get())).grid(row = 4, column=1)






root.mainloop()