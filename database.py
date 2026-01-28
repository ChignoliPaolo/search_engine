"""Connessione e accesso al database ticketing."""
import sqlite3
import os
from typing import List, Dict, Any

import config


def get_connection():
    """Restituisce una connessione al database."""
    os.makedirs(config.DATA_DIR, exist_ok=True)
    return sqlite3.connect(config.DB_PATH)


def init_db():
    """Crea le tabelle se non esistono."""
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titolo TEXT NOT NULL,
            descrizione TEXT,
            categoria TEXT,
            stato TEXT,
            priorita TEXT,
            creato_il TEXT,
            testo_ricercabile TEXT
        )
    """)
    conn.commit()
    conn.close()


def insert_ticket(titolo: str, descrizione: str, categoria: str = "",
                  stato: str = "Aperto", priorita: str = "Media") -> int:
    """Inserisce un ticket e restituisce l'id."""
    from datetime import datetime
    testo = f"{titolo} {descrizione} {categoria} {stato} {priorita}".strip()
    conn = get_connection()
    cur = conn.execute(
        """INSERT INTO tickets (titolo, descrizione, categoria, stato, priorita, creato_il, testo_ricercabile)
           VALUES (?, ?, ?, ?, ?, ?, ?)""",
        (titolo, descrizione, categoria, stato, priorita,
         datetime.now().isoformat(), testo)
    )
    conn.commit()
    tid = cur.lastrowid
    conn.close()
    return tid


def get_all_tickets() -> List[Dict[str, Any]]:
    """Restituisce tutti i ticket come lista di dizionari."""
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        "SELECT id, titolo, descrizione, categoria, stato, priorita, creato_il, testo_ricercabile FROM tickets"
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_ticket_by_id(ticket_id: int) -> Dict[str, Any] | None:
    """Restituisce un ticket per id."""
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    row = conn.execute("SELECT * FROM tickets WHERE id = ?", (ticket_id,)).fetchone()
    conn.close()
    return dict(row) if row else None
