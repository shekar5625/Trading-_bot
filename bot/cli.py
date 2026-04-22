import argparse
import logging
from client import BinanceClient
from orders import place_order
from validators import validate_order
from logging_config import setup_logging
from dotenv import load_dotenv
import os   

load_dotenv()

api_key = os.getenv("API_KEY")
api_secret = os.getenv("API_SECRET")

setup_logging()

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:
        validate_order(args.symbol, args.side, args.type, args.quantity, args.price)

        client = BinanceClient(api_key,api_secret).get_client()

        order = place_order(
            client,
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        print("\n✅ Order Success!")
        print(f"""
        ✅ Order Success!

        Symbol: {order['symbol']}
        Side: {order['side']}
        Type: {order['type']}
        Status: {order['status']}
        Executed Qty: {order['executedQty']}
        Avg Price: {order['avgPrice']}
        Order ID: {order['orderId']}
        """)

        logging.info(f"Order placed: {order}")

    except Exception as e:
        print(f"\n❌ Error: {e}")
        logging.error(str(e))


if __name__ == "__main__":
    main()