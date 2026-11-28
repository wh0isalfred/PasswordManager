# PasswordManager

A terminal password manager and password generator built with Python.

The project uses Argon2id to derive an encryption key from a master password and XChaCha20-Poly1305 to encrypt credential records before they are stored in SQLite.

## Features

- Create and unlock an encrypted vault with a master password
- Generate strong passwords
- Save passwords entered manually
- Encrypt complete credential records, including service, email, username and password
- Store encrypted records in SQLite
- View all saved accounts or search for a service
- Reveal a selected password when requested
- Confirm the master password before replacing an existing account record

## Requirements

Python 3.12 or later is recommended.

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run

Run from the project root:

```bash
python -m src.password_manager
```

On first launch, create and confirm a master password. On later launches, enter the master password to unlock the vault.

The encrypted database is created as `passwords_encrypted.db` in the project root. Database files are excluded from Git.

## Security notes

- The master password and derived encryption key are not stored in the database.
- The salt, Argon2id parameters, verifier ciphertext and verifier nonce are stored so the same key can be derived when unlocking.
- Credential metadata and passwords are encrypted together.
- Passwords are masked in the list view and revealed only after selecting a record.
- The application is a learning project and has not undergone an independent security audit. Keep a secure backup of the encrypted database and remember that losing the master password means losing access to the vault.
