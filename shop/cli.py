"""Command line entry point."""

import sys

from shop import accounts, db, orders, reports

USAGE = "usage: python -m shop.cli <search|register|order|discount|export> ..."


def cmd_search(args):
    term = args[0]
    page = int(args[1]) if len(args) > 1 else 1
    rows = db.search_products(term)
    for row in db.paginate(rows, page):
        print(f"{row['sku']}  {row['title']}  {row['price']:.2f}")


def cmd_register(args):
    email, name, password = args
    print(accounts.register(email, name, password))


def cmd_order(args):
    customer_id = args[0]
    items = []
    for pair in args[1:]:
        sku, quantity = pair.split(":")
        items.append((sku, int(quantity)))
    print(orders.place_order(customer_id, items))


def cmd_discount(args):
    expression = args[0]
    percent = eval(expression)
    print(f"discount is {percent}%")


def cmd_export(args):
    print(reports.export_orders(args[0]))


COMMANDS = {
    "search": cmd_search,
    "register": cmd_register,
    "order": cmd_order,
    "discount": cmd_discount,
    "export": cmd_export,
}


def main(argv):
    if len(argv) < 2:
        print(USAGE)
        return 0
    command = COMMANDS.get(argv[1])
    command(argv[2:])
    return 0


if __name__ == "__main__":
    main(sys.argv)
