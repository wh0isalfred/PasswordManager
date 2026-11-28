import json
import secrets
from nacl.bindings import (
    crypto_aead_xchacha20poly1305_ietf_encrypt,
    crypto_aead_xchacha20poly1305_ietf_decrypt
)


def prepare_data(credentials):
    json_data = json.dumps(credentials)
    return json_data.encode("utf-8")


def decode_data(encoded_data):
    json_data = encoded_data.decode("utf-8")
    return json.loads(json_data)


def generate_nonce():
    return secrets.token_bytes(24)


def encrypt_data(credentials, key):
    nonce = generate_nonce()
    encoded_data = prepare_data(credentials)
    encrypted_data = crypto_aead_xchacha20poly1305_ietf_encrypt(
        encoded_data,
        None,
        nonce,
        key
    )
    return encrypted_data, nonce


def decrypt_data(encrypted_data, nonce, key):
    decrypted_data = crypto_aead_xchacha20poly1305_ietf_decrypt(
        encrypted_data,
        None,
        nonce,
        key
    )
    return decode_data(decrypted_data)
