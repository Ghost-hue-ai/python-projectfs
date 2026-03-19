import os
import json
import time
from time import gmtime, strftime

file = 'expense tracker/data/expense.json'
with open(file , 'r') as f:
  try:
    file_data = json.load(f)
  except json.decoder.JSONDecodeError as e:
    print("empty file found adding initial data...")
    file_data = {
      "last_index": 0,
      "expenses" : []
    }
    with open (file ,'w') as f:
      json.dump(file_data,f,indent=4)
    


# 1) Add expense 
# 2) view all the expense 
# 3) total expense
# 4) filter by category
# 5) exit
def main():
  def add_expense(amount , category , description):
    expenses = file_data['expenses']
    created_at = strftime("%a, %d %b %Y %H:%M:%S", 
             gmtime(time.time()))
    expenses.append({
      "id": file_data['last_index'] + 1,
      "amount": amount,
      "category": category,
      "description": description,
      "created_at": created_at
    })
    file_data['last_index']+=1
    with open(file ,'w') as f:
      json.dump(file_data,f,indent =4)
    print("\n Expense added successfully \n")

  def view_all_expense():
    expenses = file_data['expenses']
    print("\n expenses : \n")
    for expense in expenses:
      print(f' id:{expense['id']} \n amount: {expense['amount']} \n category: {expense['category']} \n description: {expense['description']} \n created_at : {expense['created_at']} \n\n')

  def get_total_expense():
    expenses = file_data['expenses']
    total_expense = 0
    for expense in expenses:
      total_expense+=expense['amount']
      
    return total_expense
  
  def filter_expenses(query):
    expenses = file_data['expenses']
    
    for expense in expenses:
      if(expense['category'].lower() == query.lower()):
        print(f' id:{expense['id']} \n amount: {expense['amount']} \n category: {expense['category']} \n description: {expense['description']} \n created_at : {expense['created_at']} \n\n')
        
        
      
  
  while True:
    print(" 1) add expense \n 2) view all your expense \n 3) get total expense \n 4) filter expense by category \n 5) exit the program")
    try:
      choice = int(input("Enter your choice : "))
      if choice > 5 or choice < 0 :
        print("\n \n choice must be between 0 - 5 \n \n")
        continue
    except ValueError as e :
      print("\n \n please chooose a number \n \n")
      
    
    match choice : 
      case 1 :
        try:
          amount = int(input("enter the amount : "))
        except ValueError:
          print("\n \n amount must be a number")
          continue
        category = input("enter the category of this expense : ")
        description = input("enter a short description for this expense : ")
        
        add_expense(amount,category,description)
      case 2 : 
        view_all_expense()
      case 3 : 
        print("\n\n your total expense is :",get_total_expense())
      case 4 :
        query = input("enter a category of expense : ")
        filter_expenses(query)
      case 5 :
        print("\n exiting program... \n")
        break
      case _:
        print("invalid input")

    
        

if __name__ == "__main__":
  main()


