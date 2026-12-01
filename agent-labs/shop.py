"""A fake bookshop: the world your agents act on."""
ORDERS = {
    "A100": {"customer": "mia@example.com", "status": "delivered", "total": 42.0, "item": "Dune"},
    "A101": {"customer": "mia@example.com", "status": "lost", "total": 18.5, "item": "Emma"},
    "A102": {"customer": "raj@example.com", "status": "shipped", "total": 30.0, "item": "Ulysses"},
}

def schema(name, description, **params):
    return {"type": "function", "function": {"name": name, "description": description,
            "parameters": {"type": "object", "properties": params, "required": list(params)}}}

S = {"type": "string"}
SCHEMAS = [
    schema("find_orders", "List order ids for a customer email.", email=S),
    schema("get_order", "Get status, total and item for one order id such as A101.", order_id=S),
    schema("refund_order", "Refund an order. Only for orders whose status is 'lost'.", order_id=S),
]

def make_tools():
    """Fresh state each time, so trials never contaminate each other."""
    orders = {k: dict(v) for k, v in ORDERS.items()}
    def find_orders(email):
        return [k for k, v in orders.items() if v["customer"] == email]
    def get_order(order_id):
        if order_id not in orders:
            raise ValueError(f"No order {order_id!r}. Use find_orders to list valid ids.")
        return orders[order_id]
    def refund_order(order_id):
        o = get_order(order_id)
        if o["status"] != "lost":
            raise ValueError(f"Order {order_id} is {o['status']!r}; only 'lost' orders can be refunded.")
        o["status"] = "refunded"
        return {"refunded": o["total"]}
    return {"find_orders": find_orders, "get_order": get_order, "refund_order": refund_order}, orders
