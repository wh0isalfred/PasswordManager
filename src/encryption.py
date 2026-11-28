import json
import secrets
from nacl.bindings import crypto_aead_xchacha20poly1305_ietf_encrypt, crypto_aead_xchacha20poly1305_ietf_decrypt
from src.key_derivation import derive_key, generate_salt

# encode the data from unicode to bytes
def prepare_data(credentials):
    json_data = json.dumps(credentials)
    encoded_data = json_data.encode('utf-8')
    return encoded_data

#decode the data from bytes to unicode
def decode_data(encoded_data):
    json_data = encoded_data.decode('utf-8')
    credentials = json.loads(json_data)
    return credentials

# our random nonce
def generate_nonce():
    nonce = secrets.token_bytes(24)
    return nonce


# actually encrypt the data
def encrypt_data(credentials, key):
    nonce = generate_nonce()
    encoded_data = prepare_data(credentials)
    encrypted_data = crypto_aead_xchacha20poly1305_ietf_encrypt(encoded_data, None, nonce, key)
    return encrypted_data, nonce

# decrypt the data
def decrypt_data(encrypted_data, nonce, key):
    decrypted_data = crypto_aead_xchacha20poly1305_ietf_decrypt(encrypted_data, None, nonce, key)
    credentials = decode_data(decrypted_data)
    return credentials

