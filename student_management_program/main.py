import os
import sqlite3


os.makedirs("student_management_program/database",exist_ok=True )
database = "student_management_program/database/database.db"
conn = sqlite3.Connection(database)
cur = conn.cursor()
conn.execute("PRAGMA foreign_keys = ON")


def create_table():
  cur.execute("""
  CREATE TABLE IF NOT EXISTS Students(
  std_id INTEGER PRIMARY KEY,
  std_name TEXT,
  class INTEGER
  )
  """)
  cur.execute("""
  CREATE TABLE IF NOT EXISTS Students_records(
  std_id INTEGER PRIMARY KEY,
  first_term REAL,
  second_term REAL,
  third_term REAL,
  final_term REAL,
  FOREIGN KEY(std_id) REFERENCES  Students(std_id)
  )
  """)
  conn.commit()

def insert_std(std_id , std_name , std_class):
  try:
    cur.execute("""
    INSERT INTO Students VALUES(?, ?, ?)
    """,(std_id , std_name , std_class))
    conn.commit()
  except sqlite3.IntegrityError:
    print(f"primary key {std_id} is already in the database ,cannot use again.")
    
  
def insert_std_record(std_id,first_t=None,sec_t=None,third_t=None,final_t=None):
  try:
    cur.execute("""
    INSERT INTO Students_records VALUES(?,?,?,?,?)
    """,(std_id,first_t,sec_t,third_t,final_t))
    conn.commit()
  except sqlite3.IntegrityError:
    print("no student with std_id : {std_id} found in the student record , please add student in the db before putting any record for them .")

  

def update_std_record(std_id,first_t=None,sec_t=None,third_t=None,final_t=None):
  try:
    cur.execute("""
    UPDATE Students_records
    SET first_term = COALESCE(?,first_term),
    SET second_term = COALESCE(?,second_term), 
    SET third_term = COALESCE(?,third_term), 
    SET final_term = COALESCE(?,final_term) 
    WHERE std_id = 
    """,(first_t,sec_t,third_t,final_t,std_id))#COALESE takes two value(a,b) and returns the first none Null value
    conn.commit()
  except sqlite3.IntegrityError:
    print("failed updating the student data")

def delete_std_record(std_id):
  cur.execute("""
  DELETE FROM Students_records WHERE std_id = ?
  """,(std_id,))
  cur.execute("""
  DELETE FROM Students WHERE std_id == ?
  """,(std_id,))

  conn.commit()


def print_table():
  cur.execute("""
  SELECT * FROM Students
  """)
  for row in cur:
    print(row)
  cur.execute("""
  SELECT * FROM Students_records
  """)
  for row in cur:
    print(row)

def main():
  create_table()
  print("""
      Choose: \n
      1) To add a student to database.\n
      2) To add a student's record in the database. \n
      3) To update a student's record in the database. \n
      4) To delete a student's record from the database. \n
      5) Tp print the table. \n
      0) To quit the program.
      """)
 

  while (choice := int(input("Enter your choice "))) != 0:
    
    match choice:
      case 1 :
        try:
          std_id = int(input("Enter student's id : "))
          std_class = int(input("Enter student's class : "))
          if(std_class <= 0 or std_class > 12 ):
            raise ValueError("")
            continue
        except ValueError:
          print("Please enter a valid input!!!")
          continue
        std_name = input("Enter student's name : ")
        if std_name.isdigit():
          print("student name cannot contain digit")
        insert_std(std_id , std_name , std_class)
    
      case 2:
        try:
          std_id = int(input("Enter student's id : "))
          print("Press enter to not provide a value .\n")
          f_t = int(input("Enter the GPA of the student in first term : "))
          s_t = int(input("Enter the GPA of the student in sec term : "))
          t_t = int(input("Enter the GPA of the student in third term : "))
          l_t = int(input("Enter the GPA of the student in final term : "))
        except ValueError:
          print("Please enter a valid input!!!")
          continue
        

        insert_std_record(std_id,f_t,s_t,t_t,l_t)
        
      case 3:
        try:
           sstd_id = int(input("Enter the std_id : "))
        except ValueError:
          print("Please enter a valid id")
          continue
        
        print("press enter to not provide a value .\n")
        f_t = int(input("Enter the GPA of the student in first term : "))
        s_t = int(input("Enter the GPA of the student in sec term : "))
        t_t = int(input("Enter the GPA of the student in third term : "))
        l_t = int(input("Enter the GPA of the student in final term : "))
        update_std_record(std_id,f_t,s_t,t_t,l_t)
      case 4:
        try:
          std_id = int(input("Enter a std_id to delete that student : "))
        except ValueError:
          print("Enter a valid sstd_id")
          continue
          
        delete_std_record(std_id)

      case 0:
        conn.commit()
        conn.close()
        break
      case 5:
        print_table()
        continue


if __name__ =="__main__":
  main()