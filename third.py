import sqlite3
import tkinter as tk
from tkinter import messagebox
import re

conn = sqlite3.connect("project.db")
cursor = conn.cursor()
cursor.execute("""
    Create table if not exists users (
        id integer Primary key autoincrement,
        name text,
        age integer,
        email text,
        password text    
    )           
    """)
conn.commit()

root = tk.Tk()
root.geometry("400x500")
root.title("Registration Page")

name_var = tk.StringVar()
age_var = tk.StringVar()
email_var = tk.StringVar()
password_var = tk.StringVar()

def validate_name(name):
    if len(name) < 3:
        return False, "Name must be at least 3 characters"
    if any(char.isdigit() for char in name):
        return False, "Name cannot contain numbers"
    return True, ""

def validate_age(age):
    try:
        age = int(age)
        if age < 18 or age > 120:
            return False, "Age must be between 18 and 120"
        return True, ""
    except ValueError:
        return False, "Age must be a valid number"

def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(pattern, email):
        return False, "Invalid email format"
    
    cursor.execute("Select * from users where email = ?", (email,))
    if cursor.fetchone():
        return False, "Email already registered"
    return True, ""

def validate_password(password):
    if len(password) < 6:
        return False, "Password must be at least 6 characters"
    if not any(char.isupper() for char in password):
        return False, "Password must contain at least one uppercase letter"
    if not any(char.isdigit() for char in password):
        return False, "Password must contain at least one number"
    return True, ""

def register():
    name = name_var.get().strip()
    age = age_var.get().strip()
    email = email_var.get().strip()
    password = password_var.get()
    
    if not name or not age or not email or not password:
        messagebox.showerror("Validation", "All fields cannot be empty")
        return
    
    is_valid, msg = validate_name(name)
    if not is_valid:
        messagebox.showerror("Name Error", msg)
        return
    
    is_valid, msg = validate_age(age)
    if not is_valid:
        messagebox.showerror("Age Error", msg)
        return
    
    is_valid, msg = validate_email(email)
    if not is_valid:
        messagebox.showerror("Email Error", msg)
        return
    
    is_valid, msg = validate_password(password)
    if not is_valid:
        messagebox.showerror("Password Error", msg)
        return
    
    try:
        cursor.execute(
            "Insert into users (name, age, email, password) values(?,?,?,?)",
            [name, int(age), email, password])
        conn.commit()
        messagebox.showinfo("Congratulations", "Registered Successfully")
        name_var.set("")
        age_var.set("")
        email_var.set("")
        password_var.set("")
    except Exception as e:
        messagebox.showerror("Database Error", f"Error: {str(e)}")

nameLabel = tk.Label(root, text="Name", font=("Arial", 12, "bold"))
nameLabel.pack(pady=5)
nameEntry = tk.Entry(root, textvariable=name_var, font=("Arial", 12))
nameEntry.pack(pady=5)

ageLabel = tk.Label(root, text="Age", font=("Arial", 12, "bold"))
ageLabel.pack(pady=5)
ageEntry = tk.Entry(root, textvariable=age_var, font=("Arial", 12))
ageEntry.pack(pady=5)

emailLabel = tk.Label(root, text="Email", font=("Arial", 12, "bold"))
emailLabel.pack(pady=5)
emailEntry = tk.Entry(root, textvariable=email_var, font=("Arial", 12))
emailEntry.pack(pady=5)

passwordLabel = tk.Label(root, text="Password", font=("Arial", 12, "bold"))
passwordLabel.pack(pady=5)
passwordEntry = tk.Entry(root, textvariable=password_var, font=("Arial", 12), show="*")
passwordEntry.pack(pady=5)

btn = tk.Button(root, text="Submit", command=register, bg="green", fg="white", font=("Arial", 12, "bold"))
btn.pack(pady=20)

root.mainloop()