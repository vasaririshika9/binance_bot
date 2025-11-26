from src.utils.client import get_client
from src.utils.validation import validate_symbol, validate_qty, validate_price
from src.utils.logger import logger

def place_oco(symbol, qty, target, stop_price):
    client = get_client()

    symbol = validate_symbol(symbol)
    qty = validate_qty(qty)
    target = validate_price(target)
    stop_price = validate_price(stop_price)

    res = client.futures_oco_order(
        symbol=symbol,
        quantity=qty,
        price=target,
        stopPrice=stop_price
    )

    logger.info(f"[OCO] {symbol} TP:{target} SL:{stop_price}")
    return res
