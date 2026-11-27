import sqlite3



#Create a table to store passwords
def create_table():
    conn = sqlite3.connect("passwords.db")
    conn.execute(" CREATE TABLE IF NOT EXISTS credentials (id INTEGER PRIMARY KEY AUTOINCREMENT, service TEXT NOT NULL, email TEXT NOT NULL, username TEXT NOT NULL, password TEXT NOT NULL)")
    conn.commit()
    conn.close()

#Insert a new credential into the database
def insert_credential(service, email, username, password):
    conn = sqlite3.connect("passwords.db")
    conn.execute("INSERT INTO credentials (service, email, username, password) VALUES (?, ?, ?, ?)", (service, email, username, password))
    conn.commit()
    conn.close()

#Select all credentials from the database
def get_credentials():
    conn = sqlite3.connect("passwords.db")
    cursor = conn.execute("SELECT * FROM credentials")
    result = cursor.fetchall()
    conn.close()
    return result

def get_credentials_by_service(service):
    conn = sqlite3.connect("passwords.db")
    cursor = conn.execute("SELECT * FROM credentials WHERE service = ?", (service,))
    result = cursor.fetchall()
    conn.close()
    return result

if __name__ == "__main__":
    create_table()
    print("Database and table created successfully.")