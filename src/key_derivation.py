from argon2.low_level import hash_secret_raw, Type
import secrets

def generate_salt():
    # our random salt
    salt = secrets.token_bytes(16)  
    return salt

def derive_key(master_password, salt, time_cost, memory_cost, parallelism):
    #derive a key from the master password
    key = hash_secret_raw(
        secret=master_password.encode("utf-8"),
        salt=salt,
        time_cost=time_cost,
        memory_cost=memory_cost,
        parallelism=parallelism,
        hash_len=32,
        type=Type.ID
    )

    return key
