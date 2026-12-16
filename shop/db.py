"""Database access for the shop."""

import sqlite3
import threading

_local = threading.local()

SCHEMA = """
CREATE TABLE IF NOT EXISTS customers (
    id INTEGER PRIMARY KEY,
    email TEXT UNIQUE NOT NULL,
    name TEXT NOT NULL,
    password TEXT NOT NULL,
    created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY,
    sku TEXT UNIQUE NOT NULL,
    title TEXT NOT NULL,
    price REAL NOT NULL,
    stock INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    total REAL NOT NULL,
    status TEXT NOT NULL,
    created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS order_lines (
    order_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL,
    price REAL NOT NULL
);
"""


def connection(path="shop.db"):
    if not hasattr(_local, "conn"):
        _local.conn = sqlite3.connect(path)
        _local.conn.row_factory = sqlite3.Row
        _local.conn.executescript(SCHEMA)
    return _local.conn


def fetch_one(query, params=()):
    return connection().execute(query, params).fetchone()


def fetch_all(query, params=()):
    return connection().execute(query, params).fetchall()


def execute(query, params=()):
    cursor = connection().execute(query, params)
    connection().commit()
    return cursor.lastrowid


def search_products(term, sort="title"):
    query = f"SELECT * FROM products WHERE title LIKE '%{term}%' ORDER BY {sort}"
    return connection().execute(query).fetchall()


def paginate(rows, page, per_page=20):
    """Return one page of rows. Pages are numbered from 1."""
    start = page * per_page
    return rows[start:start + per_page]
