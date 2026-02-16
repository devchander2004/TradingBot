def validate_symbol(symbol):
    if not symbol.isalnum():
        raise ValueError("Symbol must be alphanumeric (e.g., BTCUSDT)")
    return symbol.upper()

def validate_side(side):
    side = side.upper()
    if side not in ['BUY', 'SELL']:
        raise ValueError("Side must be BUY or SELL")
    return side

def validate_order_type(order_type):
    order_type = order_type.upper()
    if order_type not in ['MARKET', 'LIMIT']:
        raise ValueError("Order type must be MARKET or LIMIT")
    return order_type

def validate_quantity(quantity):
    qty = float(quantity)
    if qty <= 0:
        raise ValueError("Quantity must be positive")
    return qty

def validate_price(price):
    if price is None:
        raise ValueError("Price is required for LIMIT orders")
    price_val = float(price)
    if price_val <= 0:
        raise ValueError("Price must be positive")
    return price_val
