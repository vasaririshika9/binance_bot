from src.utils.client import get_client
from src.utils.validation import validate_symbol, validate_qty, validate_price
from src.utils.logger import logger

def stop_limit(symbol, side, qty, stop_price, limit_price):
    client = get_client()

    symbol = validate_symbol(symbol)
    qty = validate_qty(qty)
    stop_price = validate_price(stop_price)
    limit_price = validate_price(limit_price)

    res = client.futures_create_order(
        symbol=symbol,
        side=side,
        type="STOP_LIMIT",
        quantity=qty,
        stopPrice=stop_price,
        price=limit_price,
        timeInForce="GTC"
    )

    logger.info(f"[STOP_LIMIT] {side} {symbol} STOP:{stop_price} LIMIT:{limit_price}")
    return res
