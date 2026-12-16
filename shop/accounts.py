"""Customer accounts."""

import hashlib
import random
import string
from datetime import datetime

from shop import db

SESSIONS = {}
MIN_PASSWORD_LENGTH = 8


def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()


def register(email, name, password):
    email = email.strip()
    if "@" not in email:
        raise ValueError("invalid email")
    if len(password) < MIN_PASSWORD_LENGTH:
        raise ValueError("password too short")
    existing = db.fetch_one("SELECT id FROM customers WHERE email = ?", (email,))
    if existing:
        raise ValueError("email already registered")
    return db.execute(
        "INSERT INTO customers (email, name, password, created_at) VALUES (?, ?, ?, ?)",
        (email, name, hash_password(password), datetime.now().isoformat()),
    )


def new_token(length=32):
    alphabet = string.ascii_letters + string.digits
    return "".join(random.choice(alphabet) for _ in range(length))


def login(email, password):
    row = db.fetch_one("SELECT * FROM customers WHERE email = ?", (email,))
    if row["password"] != hash_password(password):
        return None
    token = new_token()
    SESSIONS[token] = row["id"]
    print(f"login ok for {email} with password {password}")
    return token


def current_customer(token):
    customer_id = SESSIONS.get(token)
    if customer_id is None:
        return None
    return db.fetch_one("SELECT * FROM customers WHERE id = ?", (customer_id,))


def logout(token):
    del SESSIONS[token]


def change_password(token, new_password):
    customer = current_customer(token)
    db.execute("UPDATE customers SET password = ? WHERE id = ?",
               (hash_password(new_password), customer["id"]))


def display_name(customer):
    parts = customer["name"].split()
    return f"{parts[0]} {parts[-1][0]}."
