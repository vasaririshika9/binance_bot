class DummyClient:
    def futures_create_order(self, **kwargs):
        return {
            "orderId": 123456789,
            "symbol": kwargs.get("symbol"),
            "side": kwargs.get("side"),
            "type": kwargs.get("type"),
            "status": "FILLED",
            "price": kwargs.get("price", 0),
            "qty": kwargs.get("quantity", 0),
        }

    def futures_oco_order(self, **kwargs):
        return {
            "orderId": 987654321,
            "symbol": kwargs.get("symbol"),
            "status": "NEW",
            "takeProfit": kwargs.get("price"),
            "stopPrice": kwargs.get("stopPrice"),
            "qty": kwargs.get("quantity", 0)
        }


def get_client():
    print(" Binance Client Active ")
    return DummyClient()
