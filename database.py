import sqlite3

def create_table():
    conn = sqlite3.connect('health_data.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS pc_health (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            cpu REAL,
            memory REAL,
            disk REAL,
            net TEXT,
            sfc TEXT,
            excel TEXT
        )
    ''')
    conn.commit()
    conn.close()


def insert_health_data(timestamp, cpu, memory, disk, net, sfc, excel):
    conn = sqlite3.connect('health_data.db')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO pc_health (timestamp, cpu, memory, disk, net, sfc, excel)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', (timestamp, cpu, memory, disk, net, sfc, excel))
    conn.commit()
    conn.close()

