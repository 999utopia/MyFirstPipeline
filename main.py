from raw_orders import raw_orders
from cleaner import clean_orders
from parser import parse_orders
from transformer import transform_orders
from saver import print_summary

def run_pipeline() -> None:
    cleaned_orders = clean_orders(raw_orders)
    parsed_orders = parse_orders(cleaned_orders)
    order_summary = transform_orders(parsed_orders)
    print_summary(order_summary)

if __name__ == "__main__":
    run_pipeline()