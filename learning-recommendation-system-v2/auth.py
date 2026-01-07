import sqlite3, hashlib, os

DB = "database/users.db"

def connect():
    os.makedirs("database", exist_ok=True)
    return sqlite3.connect(DB)

def create_tables():
    conn = connect()
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT
    )""")

    c.execute("""
    CREATE TABLE IF NOT EXISTS history(
        user TEXT,
        course TEXT
    )""")

    conn.commit()
    conn.close()

def hash_pw(pw):
    return hashlib.sha256(pw.encode()).hexdigest()

def register(u, p):
    try:
        conn = connect()
        c = conn.cursor()
        c.execute("INSERT INTO users VALUES(NULL,?,?)", (u, hash_pw(p)))
        conn.commit()
        return True
    except:
        return False
    finally:
        conn.close()

def login(u, p):
    conn = connect()
    c = conn.cursor()
    c.execute("SELECT * FROM users WHERE username=? AND password=?", (u, hash_pw(p)))
    res = c.fetchone()
    conn.close()
    return res
