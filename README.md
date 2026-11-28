# Password Manager

**A custom encrypted password vault built with Python.**

I built this project from scratch to put my understanding of cryptography into practice, explore how sensitive information can be protected, and revive my long-deserted Python skills.

It's a terminal-based password manager that lets me generate, store and manage credentials, all protected by a master password.

## What it does

- Add passwords I've already created.
- Generate passwords and regenerate them until I'm happy.
- Store multiple accounts for the same service.
- View saved accounts or search for a specific service.
- Reveal individual passwords when needed.
- Protect the vault with a master password.

## How it works

The vault uses **Argon2id** to derive a 256-bit encryption key from the master password. A randomly generated salt and stored Argon2id parameters allow the same key to be derived again when unlocking the vault.

Credentials are encrypted using **XChaCha20-Poly1305**, an authenticated encryption algorithm. Each credential is converted into JSON, encoded into bytes and encrypted before being stored in SQLite.

A fresh 24-byte nonce is generated for each encryption operation. The application also uses an encrypted verification value to check whether the correct master password was provided when unlocking the vault.

The master password and derived encryption key are never stored in the database.

## Technologies and libraries

- **Python** – Main programming language.
- **Argon2id** (`argon2-cffi`) – Password-based key derivation.
- **XChaCha20-Poly1305** (`PyNaCl`) – Authenticated encryption.
- **SQLite** – Local database for storing encrypted credentials.
- **secrets** – Secure random number generation.

## Getting started

### Requirements

- Python 3.12+
- pip

### Installation

Clone the repository:

```bash
git clone https://github.com/wh0isalfred/PasswordManager.git
cd PasswordManager
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

On Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python -m src.password_manager
```

On first launch, you'll be asked to create a master password. You'll use it to unlock your vault on subsequent launches.

## A little more about the project

I documented the reasoning behind the cryptographic choices, how the different components work, and what I learned while building this.

**[Read my learning notes](docs/myLearningNote.md)**

## Very very important SECURITY NOTE

This is a personal learning project, not a professionally audited password manager. Although it uses established cryptographic libraries and algorithms, it hasn't undergone independent security testing.

Please don't rely on it to store important real-world credentials.