
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

# Create Argon2 password hasher
password_hasher = PasswordHasher()


def hash_password(password: str) -> str:
    """Convert a plain password into a secure hash."""
    return password_hasher.hash(password)


def verify_password(password: str, hashed_password: str) -> bool:
    """Check whether a password matches its stored hash."""
    try:
        return password_hasher.verify(hashed_password, password)
    except VerifyMismatchError:
        return False

