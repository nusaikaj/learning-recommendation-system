import sqlite3

def admin_stats():
    conn = sqlite3.connect("database/users.db")
    c = conn.cursor()

    users = c.execute("SELECT COUNT(*) FROM users").fetchone()[0]
    popular = c.execute("""
        SELECT course, COUNT(*) FROM history
        GROUP BY course ORDER BY COUNT(*) DESC
    """).fetchall()

    conn.close()
    return users, popular
