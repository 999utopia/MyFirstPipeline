def clean_orders(orders: list[dict]) -> list[dict]:
    cleaned_orders = []
    for order in orders:
        cleaned_order = {
            "id": order["id"].strip(),
            "country": (order["country"] or "").strip().upper() or "UNKNOWN",
            "amount": order["amount"],
            "status": order["status"]
        }
        cleaned_orders.append(cleaned_order)
    return cleaned_orders