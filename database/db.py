"""SQLite data layer for Spendly.

Provides a connection helper plus schema creation and development seeding.
No ORM is used; all writes go through parameterized queries.
"""

import os
import sqlite3
from datetime import datetime

from werkzeug.security import generate_password_hash

# Anchor the database file to the project root (parent of the database/ package),
# so it resolves the same way whether run via `python app.py` or pytest.
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "expense_tracker.db")

# Fixed category list — kept in sync with spec 001 §10.
CATEGORIES = ["Food", "Transport", "Bills", "Health",
              "Entertainment", "Shopping", "Other"]


def get_db():
    """Return a SQLite connection with dict-like rows and foreign keys enabled."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    """Create the users and expenses tables if they do not already exist."""
    conn = get_db()
    try:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id            INTEGER PRIMARY KEY AUTOINCREMENT,
                name          TEXT NOT NULL,
                email         TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL,
                created_at    TEXT NOT NULL DEFAULT (datetime('now'))
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS expenses (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id     INTEGER NOT NULL,
                amount      REAL NOT NULL,
                category    TEXT NOT NULL,
                date        TEXT NOT NULL,
                description TEXT,
                created_at  TEXT NOT NULL DEFAULT (datetime('now')),
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
            """
        )
        conn.commit()
    finally:
        conn.close()


def seed_db():
    """Insert demo data once. No-op if the users table already has rows."""
    conn = get_db()
    try:
        existing = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
        if existing:
            return

        cursor = conn.execute(
            "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
            ("Demo User", "demo@spendly.com", generate_password_hash("demo123")),
        )
        user_id = cursor.lastrowid

        # Dates spread across the current month, kept in YYYY-MM-DD format.
        month_prefix = datetime.now().strftime("%Y-%m-")

        # (amount, category, day-of-month, description) — at least one per category.
        sample_expenses = [
            (42.50, "Food", "03", "Groceries"),
            (12.00, "Transport", "05", "Bus pass top-up"),
            (89.99, "Bills", "07", "Electricity bill"),
            (25.00, "Health", "10", "Pharmacy"),
            (15.75, "Entertainment", "12", "Movie ticket"),
            (60.20, "Shopping", "15", "New shoes"),
            (8.40, "Other", "18", "Miscellaneous"),
            (33.10, "Food", "22", "Dinner out"),
        ]

        conn.executemany(
            """
            INSERT INTO expenses (user_id, amount, category, date, description)
            VALUES (?, ?, ?, ?, ?)
            """,
            [
                (user_id, amount, category, month_prefix + day, description)
                for amount, category, day, description in sample_expenses
            ],
        )
        conn.commit()
    finally:
        conn.close()
