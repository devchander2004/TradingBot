from bot.client import BinanceFuturesClient

try:
    client = BinanceFuturesClient()
    account_info = client.get_account_info()
    
    print("✅ Connected Successfully")
    print(account_info)

except Exception as e:
    print("❌ Connection Failed")
    print(e)
