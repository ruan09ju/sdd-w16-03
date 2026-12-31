"""資料層：所有 SQL 都在這裡。"""
import sqlite3
from contextlib import closing

import config


def _run(db_file, sql, params=()):
    with closing(sqlite3.connect(db_file)) as conn:
        conn.row_factory = sqlite3.Row
        with conn:
            cursor = conn.execute(sql, params)
            return [dict(row) for row in cursor.fetchall()], cursor.lastrowid


def init_db(db_file=config.DB_FILE):
    _run(db_file, """
        CREATE TABLE IF NOT EXISTS listings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT NOT NULL,
            title TEXT NOT NULL,
            category TEXT NOT NULL,
            condition TEXT NOT NULL,
            price INTEGER NOT NULL,
            sold INTEGER NOT NULL DEFAULT 0
        )""")


def add_listing(description, title, category, condition, price, db_file=config.DB_FILE):
    _, new_id = _run(
        db_file,
        "INSERT INTO listings (description, title, category, condition, price) VALUES (?, ?, ?, ?, ?)",
        (description, title, category, condition, price))
    return new_id


def get_listing(listing_id, db_file=config.DB_FILE):
    rows, _ = _run(db_file, "SELECT * FROM listings WHERE id = ?", (listing_id,))
    return rows[0] if rows else None


def get_unsold(category=None, db_file=config.DB_FILE):
    sql, params = "SELECT * FROM listings WHERE sold = 0", ()
    if category:
        sql, params = sql + " AND category = ?", (category,)
    rows, _ = _run(db_file, sql, params)
    return rows


def set_sold(listing_id, db_file=config.DB_FILE):
    _run(db_file, "UPDATE listings SET sold = 1 WHERE id = ?", (listing_id,))
