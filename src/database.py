"""SQLite storage for accounts and progress.

One small database file at data/prepkit.db holds three things: who the users
are, which career track each of them picked, and their per problem progress
(status plus the code they last wrote). Connections are opened per call so
the module is safe to use from Streamlit reruns and subprocesses alike.
"""

import os
import sqlite3
from datetime import datetime, timezone

from . import DATA_DIR

DB_PATH = os.path.join(DATA_DIR, "prepkit.db")

SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    username      TEXT NOT NULL UNIQUE COLLATE NOCASE,
    password_hash TEXT NOT NULL,
    salt          TEXT NOT NULL,
    career_track  TEXT,
    created_at    TEXT NOT NULL,
    last_login    TEXT
);

CREATE TABLE IF NOT EXISTS progress (
    user_id    INTEGER NOT NULL,
    problem_id TEXT NOT NULL,
    status     TEXT,
    code       TEXT,
    updated_at TEXT NOT NULL,
    PRIMARY KEY (user_id, problem_id),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
"""


def _now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def connect():
    os.makedirs(DATA_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    with connect() as conn:
        conn.executescript(SCHEMA)


def create_user(username, password_hash, salt):
    """Insert a new user and return their row. Raises ValueError if the
    username is already taken."""
    with connect() as conn:
        try:
            cur = conn.execute(
                "INSERT INTO users (username, password_hash, salt, created_at)"
                " VALUES (?, ?, ?, ?)",
                (username, password_hash, salt, _now()),
            )
        except sqlite3.IntegrityError:
            raise ValueError("That username is already taken.")
        row = conn.execute("SELECT * FROM users WHERE id = ?",
                           (cur.lastrowid,)).fetchone()
        return dict(row)


def get_user(username):
    with connect() as conn:
        row = conn.execute("SELECT * FROM users WHERE username = ?",
                           (username,)).fetchone()
        return dict(row) if row else None


def touch_login(user_id):
    with connect() as conn:
        conn.execute("UPDATE users SET last_login = ? WHERE id = ?",
                     (_now(), user_id))


def set_career_track(user_id, track_id):
    with connect() as conn:
        conn.execute("UPDATE users SET career_track = ? WHERE id = ?",
                     (track_id, user_id))


def load_progress(user_id):
    """Return {problem_id: {"status": ..., "code": ...}} for one user."""
    with connect() as conn:
        rows = conn.execute(
            "SELECT problem_id, status, code FROM progress WHERE user_id = ?",
            (user_id,),
        ).fetchall()
    out = {}
    for r in rows:
        entry = {}
        if r["status"]:
            entry["status"] = r["status"]
        if r["code"]:
            entry["code"] = r["code"]
        out[r["problem_id"]] = entry
    return out


def save_progress(user_id, problem_id, status=None, code=None):
    """Upsert one problem's progress. Fields left as None keep their
    current value."""
    with connect() as conn:
        conn.execute(
            "INSERT INTO progress (user_id, problem_id, status, code, updated_at)"
            " VALUES (?, ?, ?, ?, ?)"
            " ON CONFLICT (user_id, problem_id) DO UPDATE SET"
            "   status = COALESCE(excluded.status, progress.status),"
            "   code = COALESCE(excluded.code, progress.code),"
            "   updated_at = excluded.updated_at",
            (user_id, problem_id, status, code, _now()),
        )


def clear_progress(user_id, problem_id):
    with connect() as conn:
        conn.execute("DELETE FROM progress WHERE user_id = ? AND problem_id = ?",
                     (user_id, problem_id))
