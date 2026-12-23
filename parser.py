def parse_float(string: str) -> float:
    try:
        return float(string)
    except ValueError:
        return 0

def get_order_tier(amount: float) -> str:
    if amount >= 200:
        return "high"
    return "standard"

def parse_orders(orders: list) -> list:
    parsed_orders = []
    for order in orders:
        parsed_amount = parse_float(order["amount"])
        parsed_order = {
            "order_id": int(order["id"]),
            "country": order["country"],
            "amount": parsed_amount,
            "status": order["status"],
            "order_tier": get_order_tier(parsed_amount)
        }
        parsed_orders.append(parsed_order)
    return parsed_orders