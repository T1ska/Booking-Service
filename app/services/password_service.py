from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
password_hasher = PasswordHasher()

def hash_password(password: str):
    password_hash = password_hasher.hash(password)
    return password_hash

def verify_password(password:str, password_hash: str):
    try:
        password_hasher.verify(password_hash, password)
    except VerifyMismatchError:
        return False
    else:
        return True
