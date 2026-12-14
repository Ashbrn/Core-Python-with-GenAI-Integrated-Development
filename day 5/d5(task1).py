# Task 1: load employee rows into SQLite, filter by department, and write matches.
import sqlite3

conn = sqlite3.connect('employee.db')
c = conn.cursor()

c.execute('''CREATE TABLE IF NOT EXISTS employee (empID INTEGER PRIMARY KEY,empName TEXT,empDepartment TEXT,empPlace TEXT,empCost INTEGER)''')
conn.commit()

with open("emp.csv", "r") as f:
    next(f)   

    for line in f:
        line = line.strip()
        if line:
            eID, eName, eDept, ePlace, eCost = line.split(",")

            eID = int(eID)
            eCost = int(eCost)

            c.execute(
                "INSERT INTO employee VALUES (?, ?, ?, ?, ?)",
                (eID, eName, eDept, ePlace, eCost)
            )

conn.commit()
print("CSV data inserted into DB.")

empd = input("Enter the employee department: ")

c.execute("SELECT * FROM employee WHERE empDepartment=?", (empd,))
rows = c.fetchall()

for row in rows:
    print(row)

with open("r1.log", "a") as log:
    for r in rows:
        empID, empName, empDept, empPlace, empCost = r
        log.write(f"{empName}:{empDept}:{empPlace}:{empCost}\n")

print("Matching records written to r1.log")

conn.close()
