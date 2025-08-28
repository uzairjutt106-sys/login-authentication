import sqlite3
DB_FILE = 'users.db'
connection = sqlite3.connect(DB_FILE)
cursor = connection.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS users(username TEXT NOT NULL,password TEXT NOT NULL)''')
cursor.execute('''INSERT INTO users(username,password)VALUES('haider','1437')''')
cursor.execute("UPDATE users SET password = ? WHERE username = ?",("2468","haider"))
cursor.execute("DELETE FROM users WHERE username = ?",("haider",))
connection.commit()
connection.close()
