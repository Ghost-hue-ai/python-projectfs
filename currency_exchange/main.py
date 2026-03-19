import tkinter as tk
from tkinter import messagebox
import requests
from tkinter import ttk

class App(ttk.Frame):
  def __init__(self,master):
    super().__init__(master)
    self.pack()
    self._create_variables()
    self._populate_options()
    self._create_widget()

  def _create_variables(self):
    self.Options = []
    self.base = tk.StringVar()
    self.target = tk.StringVar()
    self.amount = tk.StringVar()
    self.result =  tk.StringVar()
    self.result.set(2)
  

  @staticmethod
  def get_country(url):
    currency_map = {}
    res = requests.get(url)
    res_data = res.json()
    currency_map = {}  # code -> list of countries
    for country in res_data:
      for code in country.get("currencies", {}):
          currency_map.setdefault(code, []).append(country["name"]["common"])
    return currency_map


  def _populate_options(self):
    url = "https://restcountries.com/v3.1/all?fields=name,currencies,independent"
    country = self.get_country(url).keys()
    for option in country:
      self.Options.append(option)

  


  def _create_widget(self):
    title_label =ttk.Label(self,text = "Currency exchange").grid(row = 0 , column = 5) 
    value_title = ttk.Label(self,text = "Value : " ).grid(row = 2 , column = 2)
    value = ttk.Label(self, textvariable=self.result).grid(row = 2 , column=3)

    base_label = ttk.Label(self,text= "Base : ").grid(row = 3 , column=2)
    base_Option = ttk.Combobox(self , values= self.Options , state= "readonly", textvariable=self.base)
    base_Option.grid(row = 3 , column=3)
    base_Option.current(1)

    target_label = ttk.Label(self,text = "Target : ").grid(row = 3, column = 5)
    target_Option = ttk.Combobox(self , values= self.Options , state= "readonly" , textvariable=self.target)
    target_Option.grid(row = 3 , column=6)
    target_Option.current(0)

    amount_label = ttk.Label(self,text= "Amount : ").grid(row = 5 , column=2)
    amount_entry = ttk.Entry(self, textvariable= self.amount)
    amount_entry.grid(row = 5 , column=3)

    button = ttk.Button(self,text = "Find" , command= self._calculate_exchange_amount).grid(row = 5, column=5)

  def _calculate_exchange_amount(self):
    url = f"https://hexarate.paikama.co/api/rates/{self.base.get()}/{self.target.get()}/latest"
    data = requests.get(url).json()
    print(self.base.get())
    print(self.target.get())
    print(data["status_code"])
    if (data["status_code"] < 200 or data["status_code"] > 300):
      messagebox.showinfo("error","failed to get the exchange rate")
      return
    
    self.result.set(str(data["data"]["mid"]*int(self.amount.get())))
    print("result : ",self.result.get())
    
    return self.result




root = tk.Tk()
app = App(root)
root.mainloop()
