import sqlite3

conn = sqlite3.connect('health_data.db')
cursor = conn.cursor()

try:
    cursor.execute("ALTER TABLE pc_health ADD COLUMN vl_net TEXT;")
except sqlite3.OperationalError:
    print("Column vl_net already exists or error")

try:
    cursor.execute("ALTER TABLE pc_health ADD COLUMN ap_net TEXT;")
except sqlite3.OperationalError:
    print("Column ap_net already exists or error")

try:
    cursor.execute("ALTER TABLE pc_health ADD COLUMN sy_net TEXT;")
except sqlite3.OperationalError:
    print("Column sy_net already exists or error")

conn.commit()
conn.close()
