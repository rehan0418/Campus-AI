import sqlite3

conn = sqlite3.connect("database/campus.db")
cursor = conn.cursor()

# Delete all mock interview records
cursor.execute("DELETE FROM mock_interviews")

# Reset auto-increment ID
cursor.execute("DELETE FROM sqlite_sequence WHERE name='mock_interviews'")

conn.commit()
conn.close()

print("✅ All mock interview records deleted successfully.")