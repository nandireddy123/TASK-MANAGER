import sqlite3

conn = sqlite3.connect("tasks.db")
cursor = conn.cursor()

cursor.execute(
    "ALTER TABLE tasks ADD COLUMN priority TEXT"
)

conn.commit()
conn.close()

print("Priority column added successfully")