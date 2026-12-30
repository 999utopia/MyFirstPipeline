def transform_orders(orders: list[dict]) -> dict:
    summary = {
        "orders_count": len(orders),
        "paid_revenue": 0.0,
        "paid_orders_count": 0,
        "tier_counts": {"high": 0, "standard": 0},
    }
    for order in orders:
        if order["status"] == "paid":
            summary["paid_revenue"] += order["amount"]
            summary["paid_orders_count"] += 1
        summary["tier_counts"][order["order_tier"]] += 1
    return summary