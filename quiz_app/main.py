import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import os
import json

class App(ttk.Frame):
  def __init__(self,master):
    super().__init__(master)
    self.grid()
    self.columnconfigure(0, weight=1)
    self.columnconfigure(1, weight=1)

    title_label = ttk.Label(self,text="Quiz App")
    title_label.grid(row =0 , column=0, columnspan=2 , pady=10)
    self._create_variables()
    self._create_start_widget()

    #quiz frame
    self.quiz_frame = ttk.Frame(self)
    self.quiz_frame.grid(row= 1 , column=0 )
    self.quiz_frame.columnconfigure(0, weight=1)
    self.quiz_frame.columnconfigure(1, weight=1)

   

  def _create_variables(self):
    self._selected_answer = tk.StringVar(value="")
    self.score = tk.IntVar()
    self._current_ques_idx = 0
    self.question = tk.StringVar()
    self._answer = ""
    self.options= []


  def  _create_start_widget(self):
    self.start_button = ttk.Button(self , text = "Start Quiz" , command= self._start_quiz)
    self.start_button.grid(row = 1 , column = 0)

  def _start_quiz(self):
    self.start_button.destroy()
    self.load_question()
    self.show_question()
    nxt_button = ttk.Button(self , text="Next question",command= self.next_question)
    nxt_button.grid(row = 2 , column=1 , pady=10)

  def show_question(self):
    self.question.set(self.options[self._current_ques_idx]["question"])
    self._answer = self.options[self._current_ques_idx]["answer"]

    ##question labels

    question_label = ttk.Label(self.quiz_frame,textvariable=self.question)
    question_label.grid(row =0 , column=0 )
    #initializing first col
    col = 0
    #creating radio buttons
    for idx, option in enumerate(self.options[self._current_ques_idx]["options"]):
      radio = ttk.Radiobutton(
          self.quiz_frame,
          text=option,
          value=option,
          variable=self._selected_answer
      )
      radio.grid(row=idx+1, column=0, sticky="w", pady=2)
    

  def load_question(self):
    with open('quiz_app/data/data.json','r') as f:
      self.options = json.load(f)

  def check_answer(self):
    if(self._selected_answer.get() == self._answer):
      self.score.set(self.score.get()+1)
    
  def clear_quiz_frame(self):
    for widget in self.quiz_frame.winfo_children():
      widget.destroy()

  def next_question(self):
    if(self._current_ques_idx+1 == len(self.options)):
      print(self.score.get())
      self.clear_quiz_frame()
      score_label = ttk.Label(self.quiz_frame, text=f"Score: {self.score.get()}", font=("Arial", 14))
      score_label.grid(row=0, column=0, columnspan=2, pady=20)

      return "end"
    if(self._selected_answer.get() == ""):
      messagebox.showinfo("Answer not selected", "Please select an answer")
      return
    self.check_answer()
    self._current_ques_idx +=1
    self.clear_quiz_frame()
    self.show_question()

    






if __name__ == "__main__":
  root = tk.Tk()
  root.geometry("500x500")
  style = ttk.Style()
  style.theme_use('clam')
  app = App(root)
  root.mainloop()