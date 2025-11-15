import sqlite3

def init_db():
    conn = sqlite3.connect('healthcare.db')
    c = conn.cursor()
    # Create patients table
    c.execute('''
        CREATE TABLE IF NOT EXISTS patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            arrival INTEGER,
            burst INTEGER,
            priority INTEGER,
            status TEXT
        )
    ''')
    # Insert sample patients
    c.execute('DELETE FROM patients')  # Clear old data
    sample = [
        ('Alice', 0, 5, 2, 'new'),
        ('Bob', 2, 3, 1, 'new'),
        ('Charlie', 4, 2, 3, 'new'),
        ('Diana', 6, 4, 0, 'new')
    ]
    c.executemany('INSERT INTO patients (name,arrival,burst,priority,status) VALUES (?,?,?,?,?)', sample)
    conn.commit()
    conn.close()

if __name__ == '__main__':
    init_db()
