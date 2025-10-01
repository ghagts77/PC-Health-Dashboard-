# init_db.py (run once to initialize database properly)
import sqlite3

conn = sqlite3.connect('pc_health.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS pc_health (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    pc_name TEXT,
    timestamp TEXT,
    ip TEXT,
    cpu_status TEXT,
    cpu_usage REAL,
    memory_status TEXT,
    memory_usage REAL,
    disk_status TEXT,
    disk_usage REAL,
    net_status TEXT,
    POWERPNT TEXT,
   
    Excel TEXT
)
''')

conn.commit()
conn.close()
