import sqlite3
import time
last_transaction = 999999
#sqlite connection and cursor
con = sqlite3.connect("bank_management_program/database/data.db")
con.row_factory = sqlite3.Row
cur = con.cursor()
con.execute("PRAGMA foreign_keys = ON ")


def deposit(val,acc_id):
    trans_id = last_transaction+1
    date = time.strftime("%Y-%m-%d %H:%M:%S %p ",time.gmtime())
    cur.execute("""
    UPDATE Accounts
    SET balance = balance + ?
    WHERE account_id = ?
    """,(val,acc_id))

    cur.execute("""
    INSERT INTO Transactions(transaction_type,sender,receiver,transaction_amount,date)
    VALUES(?,?,?,?,?)
    """,("Deposit",acc_id,None,val,date))
    con.commit()

def withdraw(val,acc_id):
  
    date = time.strftime("%Y-%m-%d %H:%M:%S %p ",time.gmtime())
    cur.execute("""
    UPDATE Accounts
    SET balance = balance - ?
    WHERE account_id = ?
    """,(val,acc_id))

    cur.execute("""
    INSERT INTO Transactions(transaction_type,sender,receiver,transaction_amount,date)
    VALUES(?,?,?,?,?)
    """,("Withdraw",acc_id,None,val,date))

    con.commit()

def transfer_money(sender_id,receiver_id,amount):
    
    date = time.strftime("%Y-%m-%d %H:%M:%S %p",time.gmtime())
    try:
      cur.execute("""
      SELECT * FROM Accounts 
      WHERE account_id = ?
      """,(receiver_id,))

      row = cur.fetchone()

      if row["status"] != "Active":
        print("\n The receiver's account is deactivated ")
        return


      cur.execute("""
      UPDATE Accounts
      SET balance = balance + ?
      WHERE account_id = ? and status = 'Active'
      """,(amount, receiver_id))


      cur.execute("""
      UPDATE Accounts 
      SET balance = balance - ?
      WHERE account_id = ?
      """,(amount,sender_id))
      

      cur.execute("""
      INSERT INTO Transactions(transaction_type,sender,receiver,transaction_amount,date)
      VALUES(?,?,?,?,?)
      """,("Transfer",sender_id,receiver_id,amount,date))

      con.commit()
      print("successfully transfered money")
    except sqlite3.IntegrityError:
      print("Please check account numbers before proceeding")
      return