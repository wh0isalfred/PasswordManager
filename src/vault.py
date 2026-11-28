import secrets
from nacl.bindings import (
    crypto_aead_xchacha20poly1305_ietf_encrypt,
    crypto_aead_xchacha20poly1305_ietf_decrypt
)
from nacl.exceptions import CryptoError
from src.key_derivation import generate_salt, derive_key
from database.database import get_vault, insert_vault

TIME_COST = 3
MEMORY_COST = 65536
PARALLELISM = 4
VERIFIER = b"password-manager-vault-check"


def create_vault(master_password):
    if get_vault() is not None:
        raise ValueError("A vault already exists.")

    if not master_password:
        raise ValueError("Master password cannot be empty.")

    salt = generate_salt()
    key = derive_key(master_password, salt, TIME_COST, MEMORY_COST, PARALLELISM)
    verifier_nonce = secrets.token_bytes(24)
    encrypted_verifier = crypto_aead_xchacha20poly1305_ietf_encrypt(
        VERIFIER,
        None,
        verifier_nonce,
        key
    )

    insert_vault(
        salt,
        verifier_nonce,
        encrypted_verifier,
        TIME_COST,
        MEMORY_COST,
        PARALLELISM
    )

    return key


def unlock_vault(master_password):
    vault = get_vault()

    if vault is None:
        raise ValueError("No vault exists. Create one first.")

    _, salt, verifier_nonce, verifier, time_cost, memory_cost, parallelism = vault

    key = derive_key(
        master_password,
        salt,
        time_cost,
        memory_cost,
        parallelism
    )

    try:
        decrypted_verifier = crypto_aead_xchacha20poly1305_ietf_decrypt(
            verifier,
            None,
            verifier_nonce,
            key
        )
    except CryptoError as exc:
        raise ValueError("Incorrect master password.") from exc

    if decrypted_verifier != VERIFIER:
        raise ValueError("Vault verification failed.")

    return key
