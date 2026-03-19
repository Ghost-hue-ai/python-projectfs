import tkinter as tk 
from tkinter import ttk
from utils import utils
class App(ttk.Frame):
  def __init__(self,master):
    super().__init__(master)
    self.grid()
    self.style = ttk.Style()
    self.style.theme_use("clam")
    self._create_styles()
    self._create_variables()
    self._create_frames()
    self._create_menu()
    


  def _create_styles(self):
    self.style.theme_use("clam")
    self.style.configure(
     "Primary.TButton",
      font=("Segoe UI", 10)
    )
    self.style.map(
     "Primary.TButton",
     background=[("active", "#e6e6e6")],
     foreground=[("active", "black")]
    )
  
  def _create_frames(self):
    ##frame for just the title heading
    self.title_frame = ttk.Frame(self)
    self.title_frame.grid()

    ##frame for menu 
    self.menu_frame = ttk.Frame(self)
    self.menu_frame.grid()

    ##widget frame
    self.widget_frame = ttk.Frame(self)
    self.widget_frame.grid()

  def _create_variables(self):
    self.adding_task = tk.StringVar()
    self.task_description = tk.StringVar()
    self.columns = ("task" , "id" , "description" , "completed", "created_At")
  
  def _create_adding_to_do_widget(self):
    self._clear_frame()
    title_frame = ttk.Frame(self.widget_frame)
    title_frame.grid(row=0, column=0, sticky="ew", pady=10)
    # Back button
    menu_button = ttk.Button(title_frame, text="<--", command=self.go_back_to_menu)
    menu_button.grid(row=0, column=0, sticky="w")
    # Title label
    title_label = ttk.Label(title_frame, text="Add a Task", font=("Arial", 14, "bold"))
    title_label.grid(row=1, column=0 , pady=20)



    # Main frame
    main_frame = ttk.Frame(self.widget_frame)
    main_frame.grid(row=2, column=0, sticky="nsew")

    task_label = ttk.Label(main_frame , text = "Task : " , font=("Arial", 12))
    task_label.grid(row = 1 , column=0 , pady = 10)

    self.task_entry = ttk.Entry(main_frame , textvariable=self.adding_task)
    self.task_entry.grid(row = 1 , column = 1)

    task_description_label  = ttk.Label(main_frame , text ="Description : ")
    task_description_label.grid(row = 2 , column= 0)

    self.task_description_entry = ttk.Entry(main_frame , textvariable=self.task_description)
    self.task_description_entry.grid(row  = 2 , column= 1)

    add_task_button = ttk.Button(main_frame , text = "Add" , command= self.add_to_do)
    add_task_button.grid(row = 3 , column= 1 , pady = 20)

  def _create_menu(self):
    self.menu_frame.config(height=30)
    # Title label
    title_label = ttk.Label(self.menu_frame, text="Start by : ")
    title_label.grid(row=0, column=0, padx=(10, 20), sticky="w")

    # Buttons
    add_to_do_button = ttk.Button(
        self.menu_frame,
        text="Adding a to do",
        style="Primary.TButton",
        command=self._create_adding_to_do_widget
    )
    add_to_do_button.grid(row=0, column=2, padx=5, pady=5)


    delete_to_do = ttk.Button(
        self.menu_frame,
        text="Deleting your to do",
        style="Primary.TButton",
        command= self._add_deletingtask
    )
    delete_to_do.grid(row=0, column=4, padx=5, pady=5)

    view_to_do_button = ttk.Button(
        self.menu_frame,
        text="Viewing all your to do",
        style="Primary.TButton",
        command= self._add_viewing_tasks
    )
    view_to_do_button.grid(row=0, column=5, padx=5, pady=5)

    
  def go_back_to_menu(self ):
    self._clear_frame()
    self._create_menu()

  def _clear_frame(self):
    for widget in self.winfo_children():
      widget.destroy()
    self._create_frames()

  def _add_viewing_tasks(self):
    self._clear_frame()
    title_frame = ttk.Frame(self.widget_frame)
    title_frame.grid(row=0, column=0, sticky="ew", pady=10)
    # Back button
    menu_button = ttk.Button(title_frame, text="<--", command=self.go_back_to_menu)
    menu_button.grid(row=0, column=0, sticky="w")
    # Title label
    title_label = ttk.Label(title_frame, text="Tasks", font=("Arial", 14, "bold"))
    title_label.grid(row=1, column=0 , pady=20)

    




    # Main frame
    main_frame = ttk.Frame(self.widget_frame)
    main_frame.grid(row=2, column=0, sticky="nsew")

    self.tree = ttk.Treeview(main_frame , columns=self.columns, show= "headings")
    for col in self.columns:
      self.tree.heading(col,text= col)
      self.tree.column(col, width=100)
    
    self.tree.grid(row = 0 , column=0 ,  sticky="nsew")

    tasks = utils.get_all_tasks()
    for task_obj in tasks:
      
      task = list(task_obj.values())[0]
      id = task["id"]
      task_name = task["task"] or ("no_title")
      des = task["description"]
      created_At = task["created_At"]
      completed = task["completed"]

      self.tree.insert(
        "",
        tk.END,
        values = (task_name , id , des ,"✓" if  completed else "", created_At)
      )
    self.tree.bind("<Double-1>", self.toggle_complete)

  def _add_deletingtask(self):
    self._clear_frame()
    title_frame = ttk.Frame(self.widget_frame)
    title_frame.grid(row=0, column=0, sticky="ew", pady=10)
    # Back button
    menu_button = ttk.Button(title_frame, text="<--", command=self.go_back_to_menu)
    menu_button.grid(row=0, column=0, sticky="w")
    # Title label
    title_label = ttk.Label(title_frame, text="Delete a task by double clicking.", font=("Arial", 14, "bold"))
    title_label.grid(row=1, column=0 , pady=20)

    




    # Main frame
    main_frame = ttk.Frame(self.widget_frame)
    main_frame.grid(row=2, column=0, sticky="nsew")

    self.tree = ttk.Treeview(main_frame , columns=self.columns, show= "headings")
    for col in self.columns:
      self.tree.heading(col,text= col)
      self.tree.column(col, width=100)
    
    self.tree.grid(row = 0 , column=0 ,  sticky="nsew")

    tasks = utils.get_all_tasks()
    for task_obj in tasks:
      
      task = list(task_obj.values())[0]
      id = task["id"]
      task_name = task["task"] or ("no_title")
      des = task["description"]
      created_At = task["created_At"]
      completed = task["completed"]

      self.tree.insert(
        "",
        tk.END,
        values = (task_name , id , des ,"✓" if  completed else "", created_At)
      )
    self.tree.bind("<Double-1>", self.delete_task)

    
  def toggle_complete(self,_):
    selected = self.tree.selection()
    for item in selected:
      task,id,des,completed,created_At = self.tree.item(item , "values")
      self.tree.item(item,values = (task , id , des ,"✓" if completed == "" else "", created_At))
      utils.update_task_completion(id)
    
  def delete_task(self,_):
    selected = self.tree.selection()
    for item in selected:
      task_id = self.tree.item(item)["values"][1]

      
      
      utils.delete_task(task_id)
      self.tree.delete(item)




  def add_to_do(self):
  
    utils.add_task(self.adding_task.get() , self.task_description.get())


root = tk.Tk()
root.geometry('300x300')

app = App(root)
root.mainloop()