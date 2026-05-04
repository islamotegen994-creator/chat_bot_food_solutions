import sqlite3

def init_db():
    conn = sqlite3.connect('support_stats.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            username TEXT,
            query TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def log_query(user_id, username, query):
    conn = sqlite3.connect('support_stats.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO logs (user_id, username, query) VALUES (?, ?, ?)', 
                   (user_id, username, query))
    conn.commit()
    conn.close()