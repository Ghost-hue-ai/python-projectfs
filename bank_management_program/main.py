import sqlite3
from Bank.bank_module import bank
import os




def initialize_database():
  os.makedirs("bank_management_program/database", exist_ok=True)
  db = "bank_management_program/database/data.db"
  con = sqlite3.connect(db)
  cur = con.cursor()
  con.execute("PRAGMA foreign_keys = ON ")
  return con,cur

def login_user():
  try:
    account_id = int(input("Enter your account number : "))
  except ValueError:
    print("\nPlease enter a valid accoutn number\n")
    return
  password = str(input("Enter passkey : "))

  account = bank.log_in(account_id,password)
  return account

def main():
  con,cur =  initialize_database()
  account = None
  while True:
    print("""\nPress : \n
    1 -> To login to your bank account \n
    2 -> To view account detail \n
    3 -> To deposit in account \n
    4 -> To withdraw from the account \n
    5 -> To transfer money \n
    6 -> To Deactive an account \n
    7 -> To create an account \n
    9 -> To view transaction history \n
    0 -> To exit the program \n

    """)

    try : 
      choice = int(input("Enter your choice : "))
    except ValueError:
      print("Please enter a valid choice.")
      continue

    match choice: 
      case 1:
        account = login_user()
        continue

      case 2:
        if not account:
          account = login_user()
          continue

        account.getDetail()

      case 3: 
        if not account:
          account = login_user()
          continue
        try:
          amount = int(input("Enter a amount to deposit: "))
          if amount <= 0:
            print("Amount cannot be less than or equal to zero.")
            continue
        except ValueError:
          print("Please enter a valid amount .")
          continue
        account.deposit(amount)
     
      case 4:
        if not account:
          account = login_user()
          continue
        try:
          amount = int(input("Enter a amount to withdraw : "))
          if amount <= 0 :
            print("\nAmount cannot be less than or equal to zero.")
            continue
          if amount > account.balance:
            print("\nInsufficent balance.")
            continue
        except ValueError:
          print("\nPlease enter a valid amount .")
          continue
        account.withdraw(amount)
        
      case 5: 
        if not account:
          account = login_user()
          continue

        try:
          receiver_id = int(input("Enter the account detail of the receiver."))
        except ValueError:
          print("\n Please enter a valid account number.")
          continue

        try:
          amount = int(input("Enter the amount to transfer."))

          if amount <= 0:
            print("\n Amount cannot be zero or less than zero.") 
            continue
          elif amount > account.balance:
            print("\n Insufficient balance.")
            continue
        except ValueError:
          print("\n Please enter a valid amount.")
          continue
        
        account.send_money(receiver_id,amount)
        
      case 6:
        try:
          acc_id = int(input("Enter the account number to deactivate: "))
        except ValueError:
          print("Enter a valid account_id")
          continue

        bank.delete_account(acc_id)
        account = None
      
      case 8:
        bank.get_Account_table()

      case 7:
        holders_name = input('Enter the account owner name : ')
        password = input("Set a password for the account : ")

        bank._create_account(holders_name,password)
      
      case 10 :
        bank.getTables()
      case 9:
        if not account:
          account = login_user()
          continue
        account.view_transaction_history()

      case 0:
        print("\nThank you for using this program...Bye!")
        con.close()
        break
      case _:
        print("\nPlease choice from 0-6.")
        continue


  
  


if __name__ == "__main__":
  main()