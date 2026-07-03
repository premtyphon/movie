"""Authentication service with salted password hashing."""

from __future__ import annotations

import hashlib
import hmac
import os
import re
from dataclasses import dataclass

from database.db_manager import DatabaseManager


USERNAME_PATTERN = re.compile(r"^[A-Za-z0-9_]{3,30}$")
EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


@dataclass(frozen=True)
class AuthResult:
    success: bool
    message: str
    user: dict | None = None


class AuthService:
    """Handles validation, signup, and login."""

    def __init__(self, db: DatabaseManager) -> None:
        self.db = db

    @staticmethod
    def _hash_password(password: str, salt: bytes | None = None) -> tuple[str, str]:
        """Hash a password using PBKDF2-HMAC-SHA256.

        The salt is stored next to the hash. Verification uses constant-time
        comparison to reduce timing attack risk.
        """
        salt = salt or os.urandom(32)
        password_hash = hashlib.pbkdf2_hmac(
            "sha256", password.encode("utf-8"), salt, 120_000
        )
        return password_hash.hex(), salt.hex()

    @staticmethod
    def validate_signup(username: str, email: str, password: str) -> tuple[bool, str]:
        if not USERNAME_PATTERN.match(username):
            return False, "Username must be 3-30 characters and use letters, numbers, or underscores."
        if not EMAIL_PATTERN.match(email):
            return False, "Enter a valid email address."
        if len(password) < 8:
            return False, "Password must contain at least 8 characters."
        if password.lower() == password or password.upper() == password or not any(ch.isdigit() for ch in password):
            return False, "Password must include upper/lowercase letters and at least one number."
        return True, "Valid"

    def signup(self, username: str, email: str, password: str) -> AuthResult:
        username = username.strip()
        email = email.strip().lower()
        valid, message = self.validate_signup(username, email, password)
        if not valid:
            return AuthResult(False, message)
        if self.db.get_user_by_username(username):
            return AuthResult(False, "Username already exists.")
        if self.db.get_user_by_email(email):
            return AuthResult(False, "Email already exists.")

        password_hash, salt = self._hash_password(password)
        role = "admin" if username.lower() == "admin" else "user"
        self.db.create_user(username, email, password_hash, salt, role)
        return AuthResult(True, "Account created successfully. Please log in.")

    def login(self, username: str, password: str) -> AuthResult:
        username = username.strip()
        user_row = self.db.get_user_by_username(username)
        if not user_row:
            return AuthResult(False, "Invalid username or password.")

        expected_hash = user_row["password_hash"]
        salt = bytes.fromhex(user_row["salt"])
        actual_hash, _ = self._hash_password(password, salt=salt)
        if not hmac.compare_digest(actual_hash, expected_hash):
            return AuthResult(False, "Invalid username or password.")

        self.db.update_last_login(int(user_row["id"]))
        user = {
            "id": int(user_row["id"]),
            "username": user_row["username"],
            "email": user_row["email"],
            "role": user_row["role"],
        }
        return AuthResult(True, "Logged in successfully.", user)
