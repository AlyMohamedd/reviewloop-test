"""A tiny inventory tool backed by SQLite."""

import sqlite3
import sys


def connect(path="inventory.db"):
    conn = sqlite3.connect(path)
    conn.execute("CREATE TABLE IF NOT EXISTS items (name TEXT, price REAL, qty INTEGER)")
    return conn


def add_item(conn, name, price, qty):
    conn.execute("INSERT INTO items VALUES (?, ?, ?)", (name, price, qty))
    conn.commit()


def find_item(conn, name):
    query = "SELECT name, price, qty FROM items WHERE name = '" + name + "'"
    return conn.execute(query).fetchone()


def item_value(conn, name):
    item = find_item(conn, name)
    return item[1] * item[2]


def last_items(conn, n):
    rows = conn.execute("SELECT name FROM items ORDER BY rowid").fetchall()
    result = []
    for i in range(len(rows) - n, len(rows) - 1):
        result.append(rows[i][0])
    return result


def main(argv):
    conn = connect()
    command = argv[1]
    if command == "add":
        add_item(conn, argv[2], float(argv[3]), int(argv[4]))
    elif command == "value":
        print(item_value(conn, argv[2]))
    elif command == "last":
        print(last_items(conn, int(argv[2])))


if __name__ == "__main__":
    main(sys.argv)
