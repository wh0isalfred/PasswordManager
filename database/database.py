import sqlite3


#Create our main database and tables

#vault table
def create_vault_table():
    conn = sqlite3.connect("passwords_encrypted.db")
    conn.execute(" CREATE TABLE IF NOT EXISTS vault (id INTEGER PRIMARY KEY AUTOINCREMENT, salt BLOB NOT NULL, verifier_nonce BLOB NOT NULL, verifier BLOB NOT NULL, time_cost INTEGER NOT NULL, memory_cost INTEGER NOT NULL, parallelism INTEGER NOT NULL)")
    conn.commit()
    conn.close()

#credentials table
def create_credentials_table():
    conn = sqlite3.connect("passwords_encrypted.db")
    conn.execute(" CREATE TABLE IF NOT EXISTS credentials (id INTEGER PRIMARY KEY AUTOINCREMENT, ciphertext BLOB NOT NULL, nonce BLOB NOT NULL)")
    conn.commit()
    conn.close()

#insert encrypted credentials
def insert_encrypted_credentials(ciphertext, nonce):
    conn = sqlite3.connect("passwords_encrypted.db")
    conn.execute("INSERT INTO credentials (ciphertext, nonce) VALUES (?, ?)", (ciphertext, nonce))
    conn.commit()
    conn.close()

#get encrypted credentials
def get_encrypted_credentials():
    conn = sqlite3.connect("passwords_encrypted.db")
    cursor = conn.execute("SELECT * FROM credentials")
    result = cursor.fetchall()
    conn.close()
    return result

##define vault
def insert_vault(salt, verifier_nonce, verifier, time_cost, memory_cost, parallelism):
    conn = sqlite3.connect("passwords_encrypted.db")
    conn.execute("INSERT INTO vault (salt, verifier_nonce, verifier, time_cost, memory_cost, parallelism) VALUES (?, ?, ?, ?, ?, ?)", (salt, verifier_nonce, verifier, time_cost, memory_cost, parallelism))
    conn.commit()
    conn.close()

#get vault
def get_vault():
    conn = sqlite3.connect("passwords_encrypted.db")
    cursor = conn.execute("SELECT * FROM vault")
    result = cursor.fetchone()
    conn.close()
    return result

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
    create_vault_table()
    create_credentials_table()
    print("Encrypted database and tables created successfully.")