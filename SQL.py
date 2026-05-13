# Name: Eric Mongeon
# Assignment: SQL and Python
# Reflection: I liked seeing the data come together through the JOIN query.
# What I struggled with was a typo with "Minimum" that caused errors until I deleted the old database file.
# Two things I learned was 1. How to use Python's sqlite3 module to create and query a database. 2. How SQL JOINs link multiple tables together using matching columns.

import sqlite3

conn = sqlite3.connect("retirement.db")
cursor = conn.cursor()

# create tables
cursor.execute("""
    CREATE TABLE IF NOT EXISTS Employee (
        EmployeeID INTEGER,
        Name TEXT
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS Pay (
        EmployeeID INTEGER,
        Year INTEGER,
        Earnings REAL
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS SocialSecurityMin (
        Year INTEGER,
        Minimum REAL
    )
""")

# check if data exists
cursor.execute("SELECT COUNT(*) FROM Employee")
count = cursor.fetchone()[0]

if count == 0:
    # insert data
    with open("Employee.txt", "r") as f:
        next(f) 
        for line in f:
            parts = line.strip().split(",")
            cursor.execute(
                "INSERT INTO Employee VALUES (?, ?)",
                (int(parts[0]), parts[1])
            )

    with open("Pay.txt", "r") as f:
        # insert data
        next(f)
        for line in f:
            parts = line.strip().split(",")
            cursor.execute(
                "INSERT INTO Pay VALUES (?, ?, ?)",
                (int(parts[0]), int(parts[1]), float(parts[2]))
            )
    
    with open("SocialSecurityMinimum.txt", "r") as f:
        # insert data
        next(f)
        for line in f:
            parts = line.strip().split(",")
            cursor.execute(
                "INSERT INTO SocialSecurityMin VALUES (?, ?)",
                (int(parts[0]), float(parts[1]))
            )

    conn.commit()

# join tables 
cursor.execute("""
    SELECT e.Name, p.Year, p.Earnings, s.Minimum
    FROM Employee e
    JOIN Pay p ON e.EmployeeID = p.EmployeeID
    JOIN SocialSecurityMin s ON p.Year = s.Year
    ORDER BY e.Name, p.Year
""")

rows = cursor.fetchall()

print(f"{'Employee Name':<20} {'Year':<10} {'Earnings':>12} {'Minimum':>12} {'Include'}")

for row in rows:
    name     = row[0]
    year     = row[1]
    earnings = row[2]
    minimum  = row[3]

    if earnings >= minimum:
        result = "Yes"
    else:
        result = "No"

    print(f"{name:<20} {year:<10} {earnings:>12,.2f} {minimum:>12,.2f} {result}")

conn.close()