"""SQLite data access layer.

The Streamlit app and ML pipeline talk to the database only through this class.
It centralizes schema creation, parameterized queries, and common operations.
"""

from __future__ import annotations

import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

from utils.config import DATABASE_PATH


class DatabaseManager:
    """Small production-style SQLite repository wrapper."""

    def __init__(self, db_path: Path = DATABASE_PATH) -> None:
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.initialize_database()

    @contextmanager
    def connection(self):
        """Open a connection with row dictionaries and automatic cleanup."""
        conn = sqlite3.connect(self.db_path, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
            conn.commit()
        except sqlite3.Error:
            conn.rollback()
            raise
        finally:
            conn.close()

    def initialize_database(self) -> None:
        """Create all tables required by the platform."""
        with self.connection() as conn:
            cursor = conn.cursor()
            cursor.executescript(
                """
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT NOT NULL UNIQUE,
                    email TEXT NOT NULL UNIQUE,
                    password_hash TEXT NOT NULL,
                    salt TEXT NOT NULL,
                    role TEXT NOT NULL DEFAULT 'user',
                    created_at TEXT NOT NULL,
                    last_login TEXT
                );

                CREATE TABLE IF NOT EXISTS interactions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    item_id INTEGER NOT NULL,
                    action TEXT NOT NULL,
                    rating REAL,
                    metadata TEXT,
                    created_at TEXT NOT NULL,
                    FOREIGN KEY (user_id) REFERENCES users(id)
                );

                CREATE TABLE IF NOT EXISTS favorites (
                    user_id INTEGER NOT NULL,
                    item_id INTEGER NOT NULL,
                    created_at TEXT NOT NULL,
                    PRIMARY KEY (user_id, item_id),
                    FOREIGN KEY (user_id) REFERENCES users(id)
                );

                CREATE TABLE IF NOT EXISTS search_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    query TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    FOREIGN KEY (user_id) REFERENCES users(id)
                );

                CREATE INDEX IF NOT EXISTS idx_interactions_user
                    ON interactions(user_id, created_at);
                CREATE INDEX IF NOT EXISTS idx_interactions_item
                    ON interactions(item_id, action);
                CREATE INDEX IF NOT EXISTS idx_search_user
                    ON search_history(user_id, created_at);
                """
            )

    @staticmethod
    def now() -> str:
        """UTC timestamp for consistent audit fields."""
        return datetime.now(timezone.utc).isoformat()

    def fetch_one(self, query: str, params: Iterable[Any] = ()) -> sqlite3.Row | None:
        with self.connection() as conn:
            return conn.execute(query, tuple(params)).fetchone()

    def fetch_all(self, query: str, params: Iterable[Any] = ()) -> list[sqlite3.Row]:
        with self.connection() as conn:
            return conn.execute(query, tuple(params)).fetchall()

    def execute(self, query: str, params: Iterable[Any] = ()) -> int:
        with self.connection() as conn:
            cursor = conn.execute(query, tuple(params))
            return int(cursor.lastrowid or 0)

    def create_user(
        self, username: str, email: str, password_hash: str, salt: str, role: str = "user"
    ) -> int:
        return self.execute(
            """
            INSERT INTO users (username, email, password_hash, salt, role, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (username, email, password_hash, salt, role, self.now()),
        )

    def get_user_by_username(self, username: str) -> sqlite3.Row | None:
        return self.fetch_one("SELECT * FROM users WHERE username = ?", (username,))

    def get_user_by_email(self, email: str) -> sqlite3.Row | None:
        return self.fetch_one("SELECT * FROM users WHERE email = ?", (email,))

    def update_last_login(self, user_id: int) -> None:
        self.execute("UPDATE users SET last_login = ? WHERE id = ?", (self.now(), user_id))

    def log_interaction(
        self,
        user_id: int,
        item_id: int,
        action: str,
        rating: float | None = None,
        metadata: str | None = None,
    ) -> None:
        self.execute(
            """
            INSERT INTO interactions (user_id, item_id, action, rating, metadata, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (user_id, item_id, action, rating, metadata, self.now()),
        )

    def add_search(self, user_id: int, query: str) -> None:
        clean_query = query.strip()
        if clean_query:
            self.execute(
                "INSERT INTO search_history (user_id, query, created_at) VALUES (?, ?, ?)",
                (user_id, clean_query, self.now()),
            )

    def add_favorite(self, user_id: int, item_id: int) -> None:
        self.execute(
            """
            INSERT OR IGNORE INTO favorites (user_id, item_id, created_at)
            VALUES (?, ?, ?)
            """,
            (user_id, item_id, self.now()),
        )
        self.log_interaction(user_id, item_id, "favorite")

    def remove_favorite(self, user_id: int, item_id: int) -> None:
        self.execute("DELETE FROM favorites WHERE user_id = ? AND item_id = ?", (user_id, item_id))
        self.log_interaction(user_id, item_id, "unfavorite")

    def get_favorite_ids(self, user_id: int) -> set[int]:
        rows = self.fetch_all("SELECT item_id FROM favorites WHERE user_id = ?", (user_id,))
        return {int(row["item_id"]) for row in rows}

    def get_recently_viewed(self, user_id: int, limit: int = 12) -> list[int]:
        rows = self.fetch_all(
            """
            SELECT item_id, MAX(created_at) AS latest
            FROM interactions
            WHERE user_id = ? AND action = 'view'
            GROUP BY item_id
            ORDER BY latest DESC
            LIMIT ?
            """,
            (user_id, limit),
        )
        return [int(row["item_id"]) for row in rows]

    def get_user_interactions(self, user_id: int | None = None) -> list[dict[str, Any]]:
        if user_id is None:
            rows = self.fetch_all("SELECT * FROM interactions")
        else:
            rows = self.fetch_all("SELECT * FROM interactions WHERE user_id = ?", (user_id,))
        return [dict(row) for row in rows]

    def get_search_history(self, user_id: int, limit: int = 20) -> list[dict[str, Any]]:
        rows = self.fetch_all(
            """
            SELECT query, created_at
            FROM search_history
            WHERE user_id = ?
            ORDER BY created_at DESC
            LIMIT ?
            """,
            (user_id, limit),
        )
        return [dict(row) for row in rows]

    def admin_summary(self) -> dict[str, int]:
        """Return high-level counts for the admin panel."""
        return {
            "users": int(self.fetch_one("SELECT COUNT(*) AS c FROM users")["c"]),
            "interactions": int(self.fetch_one("SELECT COUNT(*) AS c FROM interactions")["c"]),
            "favorites": int(self.fetch_one("SELECT COUNT(*) AS c FROM favorites")["c"]),
            "searches": int(self.fetch_one("SELECT COUNT(*) AS c FROM search_history")["c"]),
        }
