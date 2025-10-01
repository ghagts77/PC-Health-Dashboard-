import sqlite3

conn = sqlite3.connect('health_data.db')
cursor = conn.cursor()

# Add VL_NET column
try:
    cursor.execute("ALTER TABLE pc_health ADD COLUMN vl_net TEXT")
except sqlite3.OperationalError:
    print("Column vl_net already exists")

# Add AP_NET column
try:
    cursor.execute("ALTER TABLE pc_health ADD COLUMN ap_net TEXT")
except sqlite3.OperationalError:
    print("Column ap_net already exists")

# Add SY_NET column
try:
    cursor.execute("ALTER TABLE pc_health ADD COLUMN sy_net TEXT")
except sqlite3.OperationalError:
    print("Column sy_net already exists")

# Add PowerPoint column
try:
    cursor.execute("ALTER TABLE pc_health ADD COLUMN powerpnt TEXT")
except sqlite3.OperationalError:
    print("Column powerpnt already exists")

# Add File Explorer column
try:
    cursor.execute("ALTER TABLE pc_health ADD COLUMN file_explorer TEXT")
except sqlite3.OperationalError:
    print("Column file_explorer already exists")

# Add Excel column
try:
    cursor.execute("ALTER TABLE pc_health ADD COLUMN excel TEXT")
except sqlite3.OperationalError:
    print("Column excel already exists")

conn.commit()
conn.close()

print("All necessary columns have been added (or already exist).")
