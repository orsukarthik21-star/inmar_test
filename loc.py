import sqlite3
conn = sqlite3.connect('inmar.db')
conn.execute("INSERT INTO location (id, name, description) VALUES (2, 'Center', 'Center location')")
conn.commit()
print(conn.execute("SELECT * FROM location").fetchall())
conn.close()