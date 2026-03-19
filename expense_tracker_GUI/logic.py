import os
import json
import time
file = 'expense_tracker_GUI/data/data.json'

def load_data():
  with open(file, "r") as f:
    file_data = json.load(f)

  return file_data

def add_expenses(amount , category , description):
  created_At = time.strftime("%Y %d %a %H:%M:%S ", time.gmtime())
  file_data = load_data()
  file_data['expenses'].append(
    {
        f'{file_data["lastExpense"] + 1}': {
            "id": file_data['lastExpense'] + 1,
            "amount": amount,
            "category": category,
            "description": description,
            "created_At" : created_At 
        }
    }



  )
  file_data['lastExpense']+=1
  save_data(file_data)


def save_data(data):
  with open (file ,"w") as f:
    json.dump(data,f,indent=4)


def get_all_expense():
  file_data = load_data()
  return file_data['expenses']
  
def initialize_file():
  os.makedirs("expense_tracker/data",exist_ok=True)
  if(not os.path.exists(file)):
    with open(file,'x') as f:
      data = {
        "lastExpense" : 0,
        "expenses" :[]
      }
      json.dump(data,f,indent=4)

def get_expense(category):
  file_data = load_data()
  result = []
  for expense in file_data["expenses"]:
    actual_expense = next(iter(expense.values()))

    if actual_expense["category"].lower() == category.lower():
      result.append(expense)
  
  return result

def get_total_expense():
    file_data = load_data()
    count = 0
    total = []
    for expense in file_data["expenses"]:
      count += expense["amount"]

    total.append(count)
    return total 


    




def main():
  initialize_file()


if __name__ == "__main__":
  main()