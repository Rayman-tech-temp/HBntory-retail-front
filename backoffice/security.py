from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError, VerificationError


password_hasher = PasswordHasher()

# Takes the user input password and hashes it using Argon2. Returns the hashed password.
def hash_password(password):
    return password_hasher.hash(password)

# Verifies the user input password against the stored hashed password. Returns True if they match, False otherwise.
def verify_password(password_hash, password):
    try:
        return password_hasher.verify(password_hash, password)
    except (VerifyMismatchError, VerificationError):
        return False
