"""
"""
import sqlite3
from datetime import datetime

import pandas as pd

from config import DB_PATH


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS tickets (
                id           INTEGER PRIMARY KEY AUTOINCREMENT,
                name         TEXT,
                email        TEXT,
                text         TEXT NOT NULL,
                source       TEXT DEFAULT 'text',
                category     TEXT,
                priority     TEXT,
                attack_score REAL,
                status       TEXT DEFAULT 'Pending',
                draft        TEXT,
                created_at   TEXT
            )
            """
        )


def add_ticket(name, email, text, source="text", category=None,
               priority=None, attack_score=None, status="Pending", draft=None):
    """Naya ticket save karo aur uska ID wapas do."""
    created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with get_connection() as conn:
        cur = conn.execute(
            """
            INSERT INTO tickets
                (name, email, text, source, category, priority,
                 attack_score, status, draft, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (name, email, text, source, category, priority,
             attack_score, status, draft, created_at),
        )
        return cur.lastrowid


def get_all_tickets():
    """Saare tickets ek pandas table (DataFrame) mein, naye sabse upar."""
    with get_connection() as conn:
        return pd.read_sql_query("SELECT * FROM tickets ORDER BY id DESC", conn)


def get_summary():
    """Home page ke 4 cards ke numbers."""
    with get_connection() as conn:
        cur = conn.cursor()
        total = cur.execute("SELECT COUNT(*) FROM tickets").fetchone()[0]
        voice = cur.execute("SELECT COUNT(*) FROM tickets WHERE source='voice'").fetchone()[0]
        blocked = cur.execute("SELECT COUNT(*) FROM tickets WHERE status='Blocked'").fetchone()[0]
        pending = cur.execute("SELECT COUNT(*) FROM tickets WHERE status='Pending'").fetchone()[0]
    return {"total": total, "voice": voice, "blocked": blocked, "pending": pending}
