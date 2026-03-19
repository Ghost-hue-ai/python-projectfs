from Account.Account import Account
import time
import sqlite3
con = sqlite3.connect("bank_management_program/database/data.db")
con.row_factory = sqlite3.Row
cur = con.cursor()
con.execute("PRAGMA foreign_keys = ON ")
class Bank:
  def __init__(self):
    
    cur.execute("""
    CREATE TABLE IF NOT EXISTS Accounts(
    account_id INTEGER  PRIMARY KEY AUTOINCREMENT,
    status TEXT,
    holders_name TEXT,
    pasword TEXT,
    balance REAL,
    created_At TEXT
    )
    """)
    cur.execute("""
    CREATE TABLE IF NOT EXISTS Transactions(
    transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
    transaction_type TEXT,
    sender INTEGER,
    receiver INTEGER,
    transaction_amount REAL,
    date TEXT,
    FOREIGN KEY(sender) REFERENCES Accounts(account_id),
    FOREIGN KEY(receiver) REFERENCES Accounts(account_id)
    )
    """)

    con.commit()
  
  def log_in(self,acc_id,password):
    
    cur.execute("""
    SELECT * FROM Accounts
    WHERE account_id = ? AND pasword = ?
    """,(acc_id,password))

    
    
    row = cur.fetchone()
    if row is None:
      print("\n Please check your credentials.")
      return
    if(row["status"] != "Active"):
      print("\nThis account is deactivated .")
      return

    account = Account(acc_id=row["account_id"],password="",holders_name=row["holders_name"],balance=row["balance"])
    print("\nLogged In\n")
    print(row["account_id"],row["holders_name"],row["pasword"], row["balance"], row["status"])
    print(account.balance)
    return account

  def _create_account(self,holders_name,password,balance=0 ):
    account = Account(holders_name,password,balance)
    cur.execute("""
    INSERT INTO Accounts(status,holders_name,pasword,balance,created_At)
    VALUES(?,?,?,?,?)
    """,(account.status,account.holder,account.password,account.balance,account.created_At))
    con.commit()
    account.acc_id = cur.lastrowid
    con.commit()
    print(f"account_id : {account.acc_id}")
    return account

  def delete_account(self,acc_id):
    cur.execute("""
    UPDATE Accounts 
    SET status = 'CLOSED'
    WHERE account_id = ?
    """,(acc_id,))
    if cur.rowcount == 0 :
      print("account not found")
    else : 
      con.commit()
      print("Account successfully closed")


  def get_Account_table(self):
    cur.execute("""
    SELECT * FROM Accounts
    """)
    for row in cur:
      print(row["account_id"],row["holders_name"],row["pasword"], row["balance"], row["status"])

  def getTables(self):
    cur.execute("SELECT name from sqlite_master WHERE type='table'")
    tables = cur.fetchall()
    for table in tables:
      print(table[0])



bank = Bank()

# bank_management_program
# |-Bank
# |  |-__init__.py
# |  |- Bank.py
# |-Account
# |  |- __init__.py
# |  |- Account.py
# |-main.py


