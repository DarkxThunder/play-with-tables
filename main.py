import sqlite3
import pandas as pd

conn = sqlite3.connect("company.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS Employees (
    EmpID INT PRIMARY KEY,
    Name TEXT,
    Department TEXT,
    Salary INT,
    Age INT
)
""")

employees_data = [
    (1, 'Ali', 'HR', 50000, 28),
    (2, 'Sara', 'IT', 75000, 32),
    (3, 'Abdullah', 'Finance', 60000, 29),
    (4, 'Ayesha', 'IT', 90000, 35),
    (5, 'Bilal', 'HR', 45000, 26)
]

cursor.executemany("INSERT OR IGNORE INTO Employees VALUES (?, ?, ?, ?, ?)", employees_data)
conn.commit()

df_all = pd.read_sql_query("SELECT * FROM Employees", conn)
print("All Employees:\n", df_all, "\n")

df_names_salaries = pd.read_sql_query("SELECT Name, Salary FROM Employees", conn)
print("Names and Salaries:\n", df_names_salaries, "\n")

df_it = pd.read_sql_query("SELECT * FROM Employees WHERE Department = 'IT'", conn)
print("IT Department Employees:\n", df_it, "\n")

df_min_max = pd.read_sql_query("SELECT MIN(Salary) AS LowestSalary, MAX(Salary) AS HighestSalary FROM Employees", conn)
print("Min and Max Salary:\n", df_min_max, "\n")

df_age = pd.read_sql_query("SELECT Name, Age FROM Employees WHERE Age > 30", conn)
print("Employees older than 30:\n", df_age, "\n")

df_max_it = pd.read_sql_query("SELECT MAX(Salary) AS MaxITSalary FROM Employees WHERE Department = 'IT'", conn)
print("Max Salary in IT Department:\n", df_max_it, "\n")

conn.close()