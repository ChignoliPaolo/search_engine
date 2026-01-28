"""Ticketing database connection and access."""
import sqlite3
import os
from typing import List, Dict, Any

import config


def get_connection():
    """Return a connection to the database."""
    os.makedirs(config.DATA_DIR, exist_ok=True)
    return sqlite3.connect(config.DB_PATH)


def init_db():
    """Create tables if they do not exist."""
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            category TEXT,
            status TEXT,
            priority TEXT,
            created_at TEXT,
            searchable_text TEXT
        )
    """)
    conn.commit()
    conn.close()


def insert_ticket(title: str, description: str, category: str = "",
                  status: str = "Open", priority: str = "Medium") -> int:
    """Insert a ticket and return its id."""
    from datetime import datetime
    text = f"{title} {description} {category} {status} {priority}".strip()
    conn = get_connection()
    cur = conn.execute(
        """INSERT INTO tickets (title, description, category, status, priority, created_at, searchable_text)
           VALUES (?, ?, ?, ?, ?, ?, ?)""",
        (title, description, category, status, priority,
         datetime.now().isoformat(), text)
    )
    conn.commit()
    tid = cur.lastrowid
    conn.close()
    return tid


def get_all_tickets() -> List[Dict[str, Any]]:
    """Return all tickets as a list of dictionaries."""
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        "SELECT id, title, description, category, status, priority, created_at, searchable_text FROM tickets"
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_ticket_by_id(ticket_id: int) -> Dict[str, Any] | None:
    """Return a ticket by id."""
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    row = conn.execute("SELECT * FROM tickets WHERE id = ?", (ticket_id,)).fetchone()
    conn.close()
    return dict(row) if row else None
