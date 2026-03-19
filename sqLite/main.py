##importing sqLite
import sqlite3 

##creating a connection
conn = sqlite3.connect("sqLite/test.db")
conn.execute("PRAGMA foreign_keys = ON")
curr = conn.cursor()

curr.execute("CREATE TABLE IF NOT EXISTS student( std_id INTEGER PRIMARY KEY, std_name , std_class)" )
curr.execute("CREATE TABLE IF NOT EXISTS student_grade(en,math,cs,std_id INTEGER,FOREIGN KEY(std_id) REFERENCES student(std_id))")



while((std_id := input("Enter student id or enter 'quit' to exit the program: ")) != "quit"):
  std_name = input("Enter student name : ")
  std_class = input("Enter student class : ")


  try:
    curr.execute("INSERT INTO student VALUES(? , ? , ? )",(std_id,std_name,std_class))
    conn.commit()

  except sqlite3.IntegrityError:
    print(f"std_id : {std_id} already found in the database , primary key must be unique")
    continue
  





for row in curr.execute("SELECT std_name,std_class FROM student"):
  print(row)

conn.close()
