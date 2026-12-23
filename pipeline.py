from raw_orders import raw_orders
from parser import parse_orders


def run_pipeline() -> None:
    raw_data = raw_orders
    parsed_orders = parse_orders(raw_data)
