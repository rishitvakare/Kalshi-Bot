# main.py
import os
import time
from dotenv import load_dotenv

from kalshi.auth import KalshiAuth
from kalshi.rest import KalshiRest
from trading.mm_simple import SimpleMM, BookTop

load_dotenv()

API_KEY_ID = os.environ["KALSHI_API_KEY_ID"]
PRIVATE_KEY_PATH = os.environ["KALSHI_PRIVATE_KEY_PATH"]
BASE_URL = os.environ.get("KALSHI_BASE_URL", "https://demo-api.kalshi.co")  # demo default
TICKER = os.environ["KALSHI_TICKER"]

def main():
    auth = KalshiAuth(api_key_id=API_KEY_ID, private_key_pem_path=PRIVATE_KEY_PATH)
    client = KalshiRest(auth=auth, base_url=BASE_URL)

    bal = client.get_balance()
    print("Balance response:", bal)

    strat = SimpleMM(ticker=TICKER)

    while True:
        # NOTE: you’ll replace this with proper orderbook endpoint or WS.
        # For now, just show how you'd iterate and submit.
        # You can fetch orderbook via the relevant market endpoints from the docs.
        # (Keeping this minimal so you can plug in the exact endpoint you choose.)
        print("Tick... (plug in orderbook fetch here)")
        time.sleep(2)

if __name__ == "__main__":
    main()
