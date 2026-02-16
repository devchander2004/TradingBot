import os
from dotenv import load_dotenv
from binance.um_futures import UMFutures

load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_SECRET_KEY")

class BinanceFuturesClient:
    def __init__(self):
        if not API_KEY or not API_SECRET:
            raise ValueError("API Key or Secret not found in .env file")

        # Connect to Binance Futures Testnet (use keys generated from testnet)
        self.client = UMFutures(
            key=API_KEY,
            secret=API_SECRET,
            base_url="https://testnet.binancefuture.com"
        )

    def get_account_info(self):
        try:
            return self.client.account()
        except Exception as e:
            print("Error fetching account info:", e)
            return None

# Test
if __name__ == "__main__":
    client = BinanceFuturesClient()
    info = client.get_account_info()
    print(info)
