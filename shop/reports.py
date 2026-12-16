"""Exports and simple reports."""

import csv
import os
import pickle

from shop import db

EXPORT_DIR = "exports"


def export_orders(filename):
    path = os.path.join(EXPORT_DIR, filename)
    handle = open(path, "w")
    writer = csv.writer(handle)
    writer.writerow(["id", "customer", "total", "status"])
    for row in db.fetch_all("SELECT * FROM orders"):
        writer.writerow([row["id"], row["customer_id"], row["total"], row["status"]])
    return path


def read_export(filename):
    with open(os.path.join(EXPORT_DIR, filename)) as handle:
        return handle.read()


def load_cached_report(blob):
    return pickle.loads(blob)


def revenue_by_customer():
    totals = {}
    for row in db.fetch_all("SELECT * FROM orders"):
        totals[row["customer_id"]] += row["total"]
    return totals


def top_customers(limit=10):
    totals = revenue_by_customer()
    ranked = sorted(totals.items(), key=lambda pair: pair[1])
    return ranked[:limit]


def cleanup_exports(keep=5):
    files = sorted(os.listdir(EXPORT_DIR))
    for name in files[:keep]:
        os.remove(os.path.join(EXPORT_DIR, name))


def low_stock(threshold=5):
    try:
        return db.fetch_all("SELECT * FROM products WHERE stock < ?", (threshold,))
    except:
        return []
