import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).resolve().parent.parent / "passwords_encrypted.db"


def create_vault_table():
    with sqlite3.connect(DATABASE_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS vault (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                salt BLOB NOT NULL,
                verifier_nonce BLOB NOT NULL,
                verifier BLOB NOT NULL,
                time_cost INTEGER NOT NULL,
                memory_cost INTEGER NOT NULL,
                parallelism INTEGER NOT NULL
            )
        """)


def create_credentials_table():
    with sqlite3.connect(DATABASE_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS credentials (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ciphertext BLOB NOT NULL,
                nonce BLOB NOT NULL
            )
        """)


def create_tables():
    create_vault_table()
    create_credentials_table()


def insert_encrypted_credentials(ciphertext, nonce):
    with sqlite3.connect(DATABASE_PATH) as conn:
        cursor = conn.execute(
            "INSERT INTO credentials (ciphertext, nonce) VALUES (?, ?)",
            (ciphertext, nonce)
        )
        return cursor.lastrowid


def get_encrypted_credentials():
    with sqlite3.connect(DATABASE_PATH) as conn:
        cursor = conn.execute(
            "SELECT id, ciphertext, nonce FROM credentials ORDER BY id"
        )
        return cursor.fetchall()


def update_encrypted_credential(credential_id, ciphertext, nonce):
    with sqlite3.connect(DATABASE_PATH) as conn:
        cursor = conn.execute(
            "UPDATE credentials SET ciphertext = ?, nonce = ? WHERE id = ?",
            (ciphertext, nonce, credential_id)
        )
        return cursor.rowcount == 1


def delete_encrypted_credential(credential_id):
    with sqlite3.connect(DATABASE_PATH) as conn:
        cursor = conn.execute(
            "DELETE FROM credentials WHERE id = ?",
            (credential_id,)
        )
        return cursor.rowcount == 1


def insert_vault(salt, verifier_nonce, verifier, time_cost, memory_cost, parallelism):
    with sqlite3.connect(DATABASE_PATH) as conn:
        conn.execute(
            """
            INSERT INTO vault (
                id, salt, verifier_nonce, verifier,
                time_cost, memory_cost, parallelism
            )
            VALUES (1, ?, ?, ?, ?, ?, ?)
            """,
            (salt, verifier_nonce, verifier, time_cost, memory_cost, parallelism)
        )


def get_vault():
    with sqlite3.connect(DATABASE_PATH) as conn:
        cursor = conn.execute(
            """
            SELECT id, salt, verifier_nonce, verifier,
                   time_cost, memory_cost, parallelism
            FROM vault
            WHERE id = 1
            """
        )
        return cursor.fetchone()


if __name__ == "__main__":
    create_tables()
    print("Encrypted database and tables created successfully.")
