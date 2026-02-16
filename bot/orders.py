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
        response = client.futures_create_order(**order_params)
        logger.info(f"Order response: {response}")

        print("Order Summary:")
        print(f"Symbol: {symbol}, Side: {side}, Type: {order_type}, Qty: {quantity}, Price: {price}")
        print(f"Response: orderId={response.get('orderId')}, status={response.get('status')}, executedQty={response.get('executedQty')}, avgPrice={response.get('avgPrice')}")

    except Exception as e:
        logger.error(f"Order failed: {str(e)}")
        print(f"Error placing order: {e}")
