import time
from src.utils.client import get_client
from src.utils.validation import validate_qty
from src.utils.logger import logger

def twap(symbol, side, qty, intervals, sleep_time):
    client = get_client()

    qty = validate_qty(qty)

    portion = qty / int(intervals)

    for i in range(int(intervals)):
        client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=portion
        )
        logger.info(f"[TWAP] {side} {symbol} portion:{portion}")
        time.sleep(int(sleep_time))

    print("TWAP completed.")
