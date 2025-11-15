
import time, threading, sqlite3
DB='healthcare.db'

def log(msg):
    print('[%s] %s' % (time.strftime('%H:%M:%S'), msg))

def fetch_patients():
    conn=sqlite3.connect(DB)
    c=conn.cursor()
    c.execute('SELECT id,name,arrival,burst,priority,status FROM patients ORDER BY arrival, id')
    rows=c.fetchall()
    conn.close()
    return rows

def update_status(pid, status):
    conn=sqlite3.connect(DB)
    c=conn.cursor()
    c.execute('UPDATE patients SET status=? WHERE id=?', (status, pid))
    conn.commit()
    conn.close()
