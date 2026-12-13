# Task 1: load employee rows into SQLite, filter by department, and write matches.
import sqlite3

connection = sqlite3.connect('task_employee_records.db')
cursor = connection.cursor()
cursor.execute(
    'create table task_employees '
    '(employee_id INT, employee_name TEXT, department TEXT, city TEXT, salary INT)'
)

with open('employee_records.csv', 'r') as input_file:
    for row_text in input_file:
        employee_id, employee_name, department, city, salary = row_text.split(',')
        cursor.execute(
            'insert into task_employees '
            '(employee_id, employee_name, department, city, salary) values (?, ?, ?, ?, ?)',
            (employee_id, employee_name, department, city, salary),
        )

selected_department = input('Enter a search dept:')
cursor.execute(
    'select * from task_employees where department = ?',
    (selected_department,),
)
for employee_record in cursor:
    print(employee_record)
    employee_id, employee_name, department, city, salary = employee_record
    with open('task_department_report.log', 'a') as report_file:
        report_file.write(f'{employee_name}:{department}:{city}\n')

connection.commit()
connection.close()
