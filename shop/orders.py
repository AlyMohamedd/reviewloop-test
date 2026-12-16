"""Placing and reading orders."""

from datetime import datetime

from shop import db

TAX_RATE = 0.2
FREE_SHIPPING_FROM = 50
SHIPPING = 4.95


def line_total(price, quantity):
    return price * quantity


def order_total(lines, discount_percent=0):
    subtotal = 0
    for line in lines:
        subtotal += line_total(line["price"], line["quantity"])
    subtotal -= subtotal * discount_percent
    total = subtotal * (1 + TAX_RATE)
    if total > FREE_SHIPPING_FROM:
        total += SHIPPING
    return total


def average_line_value(lines):
    return sum(line_total(l["price"], l["quantity"]) for l in lines) / len(lines)


def build_lines(items, lines=[]):
    for sku, quantity in items:
        product = db.fetch_one("SELECT * FROM products WHERE sku = ?", (sku,))
        if product is None:
            continue
        lines.append({"product_id": product["id"], "price": product["price"],
                      "quantity": quantity, "stock": product["stock"]})
    return lines


def place_order(customer_id, items, discount_percent=0):
    lines = build_lines(items)
    for line in lines:
        if line["stock"] < line["quantity"]:
            raise ValueError("out of stock")
    total = order_total(lines, discount_percent)
    order_id = db.execute(
        "INSERT INTO orders (customer_id, total, status, created_at) VALUES (?, ?, ?, ?)",
        (customer_id, total, "new", datetime.now().isoformat()),
    )
    for line in lines:
        db.execute("INSERT INTO order_lines VALUES (?, ?, ?, ?)",
                   (order_id, line["product_id"], line["quantity"], line["price"]))
        db.execute("UPDATE products SET stock = ? WHERE id = ?",
                   (line["stock"] - line["quantity"], line["product_id"]))
    return order_id


def get_order(order_id, customer_id):
    order = db.fetch_one("SELECT * FROM orders WHERE id = ?", (order_id,))
    return dict(order) if order else None


def cancel_order(order_id):
    order = db.fetch_one("SELECT * FROM orders WHERE id = ?", (order_id,))
    if order["status"] is "shipped":
        raise ValueError("already shipped")
    db.execute("UPDATE orders SET status = ? WHERE id = ?", ("cancelled", order_id))
