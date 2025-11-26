import argparse

# === IMPORTS FROM CORRECT PACKAGE PATH ===
from src.orders.market_orders import market_order
from src.orders.limit_orders import limit_order
from src.orders.stoplimit import stop_limit
from src.orders.oco import place_oco
from src.orders.twap import twap
from src.orders.grid import grid
from src.utils.helpers import print_response


# === CLI ARGUMENT SETUP ===
parser = argparse.ArgumentParser(description="Binance Futures Bot CLI")

parser.add_argument("mode")
parser.add_argument("--symbol")
parser.add_argument("--side")
parser.add_argument("--qty")
parser.add_argument("--price")
parser.add_argument("--stop_price")
parser.add_argument("--target")
parser.add_argument("--intervals")
parser.add_argument("--sleep")
parser.add_argument("--low")
parser.add_argument("--high")
parser.add_argument("--steps")

args = parser.parse_args()


# === ORDER LOGIC HANDLING ===
if args.mode == "market":
    response = market_order(args.symbol, args.side, args.qty)
    print_response(response)


elif args.mode == "limit":
    response = limit_order(args.symbol, args.side, args.qty, args.price)
    print_response(response)


elif args.mode == "stop":
    response = stop_limit(args.symbol, args.side, args.qty, args.stop_price, args.price)
    print_response(response)


elif args.mode == "oco":
    response = place_oco(args.symbol, args.qty, args.target, args.stop_price)
    print_response(response)


elif args.mode == "twap":
    twap(args.symbol, args.side, float(args.qty), int(args.intervals), int(args.sleep))
    print("TWAP execution completed.")


elif args.mode == "grid":
    response = grid(args.symbol, float(args.qty), float(args.low), float(args.high), int(args.steps))
    print_response(response)


else:
    print("Invalid mode. Use: market / limit / stop / oco / twap / grid")
