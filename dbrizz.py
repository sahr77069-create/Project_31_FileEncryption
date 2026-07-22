import sqlite3

conn = sqlite3.connect("student.db")
cursor = conn.execute(
"""create table users (id , name)"""
)

conn.commit()

