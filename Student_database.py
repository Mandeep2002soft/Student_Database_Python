import sqlite3
conn=sqlite3.connect("student.db")
cursor=conn.cursor()

cursor.execute('CREATE TABLE IF NOT EXISTS student(id INTEGER PRIMARY KEY AUTOINCREMENT,name TEXT,marks INTEGER,age INTEGER,department TEXT) ')
cursor.execute('''INSERT INTO student(name,marks,age,department)
VALUES
("John","20","75","IT"),
("Priya","21","82","CS"),
("Rohan","19","68","IT"),
("Anjali","22","90","CS"),
("Sameer","20","90","IT"),
("Kavita","21","78","CS")
''')
while True:
	print("1. show all students")
	print("2. show students with marks >= 70:")
	print("3. show students in CS department")
	print("4. Exists")
	choice= int(input("Enter the number between 1 and 4  :"))
	if choice == 1:
		cursor.execute("select * from student ;")
		data=cursor.fetchall()
		print(data)
		
	elif choice == 2:
		cursor.execute("select * from student where marks >= 70 ;")
		data=cursor.fetchall()
		print(data)
		
	elif choice == 3:
		cursor.execute(" select * from student where department = 'CS' ;")
		data=cursor.fetchall()
		print(data)
		
	elif choice == 4:
		break
	else:
		print("invalid options, try again")

conn.commit()
conn.close()