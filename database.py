import sqlite3

conn = sqlite3.connect("chat.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS chats (
    user_message TEXT,
    bot_reply TEXT
)
""")

conn.commit()
