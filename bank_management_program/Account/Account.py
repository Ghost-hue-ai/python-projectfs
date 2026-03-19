import sqlite3
import time
from bank_services.core_serives import deposit
from bank_services.core_serives import withdraw
from bank_services.core_serives import transfer_money

con = sqlite3.connect("bank_management_program/database/data.db")
con.row_factory = sqlite3.Row
cur = con.cursor()
class Account:
  def __init__(self,holders_name,password,balance=0,acc_id=0):
    self.acc_id = acc_id
    self.password = password
    self.status = "Active"
    self.holder = holders_name
    self._balance = balance
    self.created_At = time.strftime("%Y-%m-%d %H:%M:%S %p",time.gmtime())

  def deposit(self,val):
    self._balance +=val
    deposit(val,self.acc_id)

  def withdraw(self,val):
    self._balance -=val
    withdraw(val,self.acc_id)
  @property
  def balance(self):
    return self._balance
  

  def view_transaction_history(self):
    cur.execute("""
    SELECT * FROM Transactions WHERE sender = ? or receiver = ?
    """,(self.acc_id,self.acc_id))
    
    rows = cur.fetchall()
    if not rows:
      print("\n No transactions made yet." )
      return
    for row in rows:
      print(row["transaction_id"],row["transaction_type"],row["sender"],row["receiver"],row["transaction_amount"],row["date"])

  def getDetail(self):
    print("\n accId | holder | balance ")
    print(f"\n {self.acc_id}  {self.holder}  {self._balance}")

  def send_money(self,receiver_id,amount):
    transfer_money(self.acc_id,receiver_id,amount)    