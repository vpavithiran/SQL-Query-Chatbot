import sqlite3

# connect to sqlite
connection = sqlite3.connect("student.db")


#create a cursor object to insert record, create table
cursor = connection.cursor()

# create the table
table_info = """
create table STUDENT(NAME VARCHAR(25), CLASS VARCHAR(25),
SECTION VARCHAR(25), MARKS INT)
"""

cursor.execute(table_info)

# inser some more records

cursor. execute('''INSERT into STUDENT values('krish', 'Data Science', 'A',90)''')
cursor. execute('''INSERT into STUDENT values('john', 'Data Science', 'A',100)''')
cursor. execute('''INSERT into STUDENT values('mukesh', 'Data Science', 'A',86)''')
cursor. execute('''INSERT into STUDENT values('jacob', 'DEVOPS', 'A',50)''')
cursor. execute('''INSERT into STUDENT values('Dipesh', 'DEVOPS', 'A',35)''')

# display all the records
print("the inserted records are")
data = cursor.execute('''Select * from STUDENT''')
for row in data:
    print(row)

# commit 
connection.commit()
connection.close()