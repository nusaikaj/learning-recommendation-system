import sqlite3

DB = "database/users.db"

def save_history(user, course):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("INSERT INTO history VALUES(?,?)", (user, course))
    conn.commit()
    conn.close()

def get_history(user):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("SELECT course FROM history WHERE user=?", (user,))
    data = [i[0] for i in c.fetchall()]
    conn.close()
    return data

def completion_percentage(user):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM history WHERE user=?", (user,))
    done = c.fetchone()[0]
    conn.close()
    total = 20
    return min(100, int((done / total) * 100))
