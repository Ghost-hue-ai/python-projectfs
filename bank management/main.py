import os
import json
from pathlib import Path
import time
import random

file ='bank management/data/bank.json'






    
class Bank:
  def __init__(self):
    self.accounts = {}
    self.load_all_accounts()
    
  def create_account(self,holder_name,balance=0):
    acc_id = random.randint(9999,100000)
    created_At = time.strftime("%a %d %b %y %H:%M:%S",time.gmtime(time.time()))
    account = Bank_Account(acc_id,holder_name,created_At,balance)
    self.accounts[acc_id] = account
    return account
  
  def find_account(self,acc_number):
    return self.accounts[acc_number]
    
  
  def delete_account(self,acc_number):
    self.accounts.pop(acc_number)
    self.save_all_accounts()
  
  def list_accounts(self):
    for acc in self.accounts:
      print("\n",acc,"\n")

  def load_all_accounts(self):
    data = self.load_data()

    for acc_id , acc_info in data.items():
      account = Bank_Account(
        acc_id,
        acc_info['holder_name'],
        acc_info['created_At'],
        acc_info['_balance']
      )
      self.accounts[acc_id] = account

  def save_all_accounts(self):
    data = {acc_id: acc.__dict__ for acc_id,acc in self.accounts.items()}
    with open(file ,'w') as f:
      json.dump(data,f,indent=4)

  def load_data(self):
    with open(file , 'r') as f:
      data = json.load(f)
    return data
      
  



    


class Bank_Account:
  def __init__(self,account_number,holder_name,created_At,balance=0):
    self.account_number = account_number
    self.holder_name = holder_name
    self._balance = balance
    self.created_At = created_At
    
  def deposite(self,val):
    self.get_balance = self.get_balance + val
    
    
  
  def with_draw(self,val):
    self.get_balance = self.get_balance - val
  
  def show_details(self):
    print(f" account_number: {self.account_number} \n holder_name: {self.holder_name} \n created_At: {self.created_At}")
  @property
  def get_balance(self):
    return self._balance
  
  @get_balance.setter
  def get_balance(self,val):
    self._balance=val



    
    


def main():
  myFile = Path(file)
  os.makedirs("bank management/data",exist_ok=True)
  if not myFile.is_file():
      with open(file,'x') as f:
        pass
  

  bank = Bank()
  print(bank.accounts)
  while True:
    print(" 1) create a new account \n 2) deposite money \n 3) withdraw money \n 4) view account details \n 5) view your current balance \n 6) exit \n")
    
    
    
    try:
      choice = int(input("Enter your choice : "))
      if(choice < 0 or choice > 6):
        continue
    except ValueError:
      print("please choose a number!!")
      continue
    
    match choice:
      case 1:
        holder_name = input('Enter the account holder name : ')
        try:
          balance = int(input("Enter an initial balance to deposite : "))
          if balance < 0 :
            print("amount less than 0 cannot be deposite.")
            continue
        except ValueError as e:
          print("please enter a number.")
          continue



        
        account = bank.create_account(holder_name,balance)
        bank.save_all_accounts()





      case 2:
        acc_number = input("enter you account number : ")
        try:
          amount = int(input("enter a amount to deposite : "))
          if(amount < 0 ):
            print("amount less than 0 cannot be deposited.")
            continue
        except ValueError:
          print("please enter a valid number.")

        account = bank.find_account(acc_number)
        account.deposite(amount)
        bank.save_all_accounts()
      case 3:
        acc_number = input("enter you account number : ")
        try:
          amount = int(input("enter a amount to withdraw : "))
          if(amount < 0 ):
            print("amount less than 0 cannot be withdrew.")
            continue
          
        except ValueError:
          print("please enter a valid number.")

        account = bank.find_account(acc_number)

        if(amount > account.get_balance):
            print("\n insufficient balance")
            continue
        account.with_draw(amount)
        bank.save_all_accounts()
      case 4:
        acc_number = input("enter you account number : ")
        account = bank.find_account(acc_number)
        account.show_details()

        
      case 5:
        acc_number = input("enter you account number : ")
        account = bank.find_account(acc_number)
        print(account.get_balance)
      case 6:
        print("exiting the program...")
        break
  
 

if __name__ == "__main__":
  main()
