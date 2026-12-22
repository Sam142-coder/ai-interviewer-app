import hashlib
import secrets
import sqlite3
from pathlib import Path


DB_PATH = Path(__file__).resolve().parent.parent / "data" / "intervai.db"


def _connect() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DB_PATH)
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password_salt TEXT NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    return connection


def _normalise_email(email: str) -> str:
    return email.strip().lower()


def _hash_password(password: str, salt: str) -> str:
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        iterations=300_000,
    ).hex()


def create_account(name: str, email: str, password: str) -> tuple[bool, str]:
    cleaned_name = name.strip()
    cleaned_email = _normalise_email(email)

    if len(cleaned_name) < 2:
        return False, "Please enter your full name."
    if "@" not in cleaned_email or "." not in cleaned_email:
        return False, "Please enter a valid email address."
    if len(password) < 8:
        return False, "Your password must be at least 8 characters."

    salt = secrets.token_hex(16)
    password_hash = _hash_password(password, salt)

    try:
        with _connect() as connection:
            connection.execute(
                "INSERT INTO users (name, email, password_salt, password_hash) VALUES (?, ?, ?, ?)",
                (cleaned_name, cleaned_email, salt, password_hash),
            )
    except sqlite3.IntegrityError:
        return False, "An account with this email already exists."
    except sqlite3.Error:
        return False, "Account creation is unavailable right now."

    return True, "Account created successfully."


def authenticate(email: str, password: str) -> tuple[bool, dict | None, str]:
    cleaned_email = _normalise_email(email)

    if not cleaned_email or not password:
        return False, None, "Please enter your email and password."

    with _connect() as connection:
        row = connection.execute(
            "SELECT id, name, email, password_salt, password_hash FROM users WHERE email = ?",
            (cleaned_email,),
        ).fetchone()

    if row is None:
        return False, None, "Incorrect email or password."

    _, name, stored_email, salt, stored_hash = row
    candidate_hash = _hash_password(password, salt)

    if not secrets.compare_digest(candidate_hash, stored_hash):
        return False, None, "Incorrect email or password."

    return True, {"id": _, "name": name, "email": stored_email}, "Welcome back."
