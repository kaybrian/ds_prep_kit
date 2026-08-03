"""Account registration and login.

Passwords are never stored. Each user gets a random salt and the password is
run through PBKDF2 (SHA-256, 200k rounds) from the standard library, so there
is nothing extra to install and nothing sensitive in the database file.
"""

import hashlib
import hmac
import re
import secrets

from . import database

PBKDF2_ROUNDS = 200_000
USERNAME_RE = re.compile(r"^[A-Za-z0-9_]{3,30}$")


def hash_password(password, salt_hex=None):
    """Return (hash_hex, salt_hex). A fresh salt is generated when none is
    passed in."""
    if salt_hex is None:
        salt_hex = secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), bytes.fromhex(salt_hex),
        PBKDF2_ROUNDS,
    )
    return digest.hex(), salt_hex


def register(username, password):
    """Create an account. Returns (user, error) where exactly one is None."""
    username = (username or "").strip()
    if not USERNAME_RE.match(username):
        return None, ("Usernames are 3 to 30 characters: letters, digits "
                      "and underscores.")
    if len(password or "") < 6:
        return None, "Passwords need at least 6 characters."
    pw_hash, salt = hash_password(password)
    try:
        user = database.create_user(username, pw_hash, salt)
    except ValueError as e:
        return None, str(e)
    return user, None


def login(username, password):
    """Check credentials. Returns (user, error) where exactly one is None."""
    user = database.get_user((username or "").strip())
    if user is None:
        return None, "No account with that username."
    candidate, _ = hash_password(password or "", user["salt"])
    if not hmac.compare_digest(candidate, user["password_hash"]):
        return None, "Wrong password."
    database.touch_login(user["id"])
    return user, None
