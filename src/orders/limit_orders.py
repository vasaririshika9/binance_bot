from src.utils.client import get_client
from src.utils.validation import validate_symbol, validate_qty, validate_price
from src.utils.logger import logger

def limit_order(symbol, side, qty, price):
    client = get_client()

    symbol = validate_symbol(symbol)
    qty = validate_qty(qty)
    price = validate_price(price)

    res = client.futures_create_order(
        symbol=symbol,
        side=side,
        type="LIMIT",
        quantity=qty,
        price=price,
        timeInForce="GTC"
    )

    logger.info(f"[LIMIT] {side} {symbol} {qty} @ {price}")
    return res
