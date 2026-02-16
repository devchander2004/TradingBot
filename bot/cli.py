import argparse
from client import BinanceFuturesClient
from validators import validate_symbol, validate_side, validate_order_type, validate_quantity, validate_price
from logging_config import logger

def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        order_params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity
        }
        if order_type == "LIMIT":
            order_params["price"] = price
            order_params["timeInForce"] = "GTC"

        logger.info(f"Placing order: {order_params}")
        response = client.client.new_order(**order_params)  # Use the class instance
        logger.info(f"Order response: {response}")

        print(f"\nOrder Summary:\nSymbol: {symbol}\nSide: {side}\nType: {order_type}\nQuantity: {quantity}\nPrice: {price}")
        print(f"Response: orderId={response.get('orderId')}, status={response.get('status')}, executedQty={response.get('executedQty')}, avgPrice={response.get('avgPrice')}\n")

    except Exception as e:
        logger.error(f"Order failed: {e}")
        print(f"Error placing order: {e}")

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True)
    parser.add_argument("--price", required=False)
    args = parser.parse_args()

    try:
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price) if order_type == "LIMIT" else None

        client = BinanceFuturesClient()  # <-- instantiate your class
        place_order(client, symbol, side, order_type, quantity, price)

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
