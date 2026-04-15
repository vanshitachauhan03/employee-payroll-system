import tkinter as tk
import sqlite3

# Database setup
conn = sqlite3.connect('payroll.db')
cursor = conn.cursor()

cursor.execute('''CREATE TABLE IF NOT EXISTS employees (
                    name TEXT,
                    basic_salary REAL,
                    attendance INTEGER,
                    total_salary REAL
                )''')

# Function to calculate salary
def calculate_salary():
    try:
        name = entry_name.get()
        basic = float(entry_salary.get())
        attendance = int(entry_attendance.get())

        # Simple salary logic (per day calculation)
        per_day = basic / 30
        total_salary = per_day * attendance

        # Save to database
        cursor.execute("INSERT INTO employees VALUES (?, ?, ?, ?)",
                       (name, basic, attendance, total_salary))
        conn.commit()

        result_label.config(text=f"Total Salary: ₹{total_salary:.2f}")
        display_records()

    except:
        result_label.config(text="Invalid Input")

# Display records
def display_records():
    listbox.delete(0, tk.END)
    cursor.execute("SELECT * FROM employees")
    for row in cursor.fetchall():
        listbox.insert(tk.END, row)

# GUI
root = tk.Tk()
root.title("Employee Payroll System")

tk.Label(root, text="Employee Name").pack()
entry_name = tk.Entry(root)
entry_name.pack()

tk.Label(root, text="Basic Salary").pack()
entry_salary = tk.Entry(root)
entry_salary.pack()

tk.Label(root, text="Days Worked").pack()
entry_attendance = tk.Entry(root)
entry_attendance.pack()

tk.Button(root, text="Calculate Salary", command=calculate_salary).pack()

result_label = tk.Label(root, text="")
result_label.pack()

listbox = tk.Listbox(root, width=50)
listbox.pack()

display_records()

root.mainloop()
