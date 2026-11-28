from src.key_derivation import generate_salt, derive_key
from database.database import get_vault, insert_vault
import secrets
from nacl.bindings import crypto_aead_xchacha20poly1305_ietf_encrypt

TIME_COST = 3
MEMORY_COST = 65536
PARALLELISM = 4
VERIFIER = b"password-manager-vault-check"

def create_vault(master_password):
    #just incase a vault has already been made
    if get_vault() is not None:
        raise ValueError("Wetin you dey think tho! a vault already exists")
    # Generate a random salt
    salt = generate_salt()

    # Derivinf an encryption key
    key = derive_key(master_password, salt, TIME_COST, MEMORY_COST, PARALLELISM)

    # Encrypt the verifier value 
    verifier_nonce = secrets.token_bytes(24)
    encrypted_verifier = crypto_aead_xchacha20poly1305_ietf_encrypt(VERIFIER,None,verifier_nonce,key)


    # Store the vault information in the database
    insert_vault(salt, verifier_nonce, encrypted_verifier, TIME_COST, MEMORY_COST, PARALLELISM)

    return key

