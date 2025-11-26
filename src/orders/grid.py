from src.utils.client import get_client
from src.utils.logger import logger

def grid(symbol, qty, low, high, steps):
    client = get_client()

    interval = (high - low) / steps
    prices = [round(low + i * interval, 2) for i in range(steps)]

    orders = []
    for p in prices:
        res = client.futures_create_order(
            symbol=symbol,
            side="BUY",
            type="LIMIT",
            quantity=qty,
            price=p,
            timeInForce="GTC"
        )
        orders.append(res)
        logger.info(f"[GRID] {symbol} BUY {qty} @ {p}")

    return {"orders": orders, "grid_from": low, "grid_to": high}
