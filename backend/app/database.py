import sqlite3
from pathlib import Path
from urllib.parse import urlparse

from app.config import settings


def _db_path() -> str:
    url = settings.database_url
    if url.startswith("sqlite:///./"):
        return str(Path(__file__).resolve().parents[1] / url.removeprefix("sqlite:///./"))
    if url.startswith("sqlite:///"):
        return url.removeprefix("sqlite:///")
    return str(Path(__file__).resolve().parents[1] / "english_tutor.db")


def connect():
    connection = sqlite3.connect(_db_path())
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    with connect() as db:
        db.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL, password_hash TEXT NOT NULL,
            level TEXT NOT NULL DEFAULT 'Beginner', xp INTEGER NOT NULL DEFAULT 0,
            coins INTEGER NOT NULL DEFAULT 0, streak INTEGER NOT NULL DEFAULT 0, last_active TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER NOT NULL,
            activity TEXT NOT NULL, score INTEGER NOT NULL DEFAULT 0,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(id)
        );
        CREATE TABLE IF NOT EXISTS vocabulary (
            id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER NOT NULL,
            word TEXT NOT NULL, meaning TEXT NOT NULL, example TEXT DEFAULT '',
            UNIQUE(user_id, word)
        );
        """)
        # Existing local databases from earlier versions need this one-column migration.
        columns = {row[1] for row in db.execute("PRAGMA table_info(users)").fetchall()}
        if "last_active" not in columns:
            db.execute("ALTER TABLE users ADD COLUMN last_active TEXT")
        if "coins" not in columns:
            db.execute("ALTER TABLE users ADD COLUMN coins INTEGER NOT NULL DEFAULT 0")


def row_dict(row):
    return dict(row) if row else None
