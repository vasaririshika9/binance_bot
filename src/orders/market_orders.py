from src.utils.client import get_client
from src.utils.validation import validate_symbol, validate_qty
from src.utils.logger import logger

def market_order(symbol, side, qty):
    client = get_client()

    symbol = validate_symbol(symbol)
    qty = validate_qty(qty)

    res = client.futures_create_order(
        symbol=symbol,
        side=side,
        type="MARKET",
        quantity=qty
    )

    logger.info(f"[MARKET] {side} {symbol} {qty}")
    return res
