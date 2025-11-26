def validate_symbol(symbol):
    if not symbol:
        raise ValueError("Symbol required")
    return symbol


def validate_qty(qty):
    if qty is None:
        raise ValueError("Quantity required")
    qty = float(qty)
    if qty <= 0:
        raise ValueError("Quantity must be > 0")
    return qty


def validate_price(price):
    if price is None:
        raise ValueError("Price required")
    price = float(price)
    if price <= 0:
        raise ValueError("Price must be > 0")
    return price
