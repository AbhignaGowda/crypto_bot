#!/usr/bin/env python3
"""
Binance Futures Testnet Trading Bot
- Supports MARKET and LIMIT orders (BUY/SELL)
- Works on Binance USDT-M Futures Testnet
- CLI input for flexibility
- Logging of all requests, responses, and errors
"""

import os
import sys
import json
import logging
import argparse
from dotenv import load_dotenv
from binance import Client
from binance.enums import *

# Load environment variables
load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")

# Setup logging
LOG_DIR = os.path.join(os.path.dirname(__file__), "logs")
os.makedirs(LOG_DIR, exist_ok=True)

logging.basicConfig(
    filename=os.path.join(LOG_DIR, "bot.log"),
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

# Console logging
console = logging.StreamHandler(sys.stdout)
console.setLevel(logging.INFO)
console.setFormatter(logging.Formatter("%(message)s"))
logging.getLogger().addHandler(console)

class BasicBot:
    def __init__(self, api_key, api_secret, testnet=True):
        """Initialize the trading bot"""
        if not api_key or not api_secret:
            raise RuntimeError("Please set BINANCE_API_KEY and BINANCE_API_SECRET in .env")
        
        self.client = Client(api_key, api_secret, testnet=testnet)
        logging.info("Bot initialized successfully")
    
    def test_connectivity(self):
        """Test API connectivity and get account info"""
        try:
            # Test ping
            ping = self.client.futures_ping()
            logging.info("API REQUEST: futures_ping()")
            logging.info("API RESPONSE: %s", ping)
            
            # Get exchange info
            info = self.client.futures_exchange_info()
            logging.info("API REQUEST: futures_exchange_info()")
            logging.info("API RESPONSE: Found %d symbols", len(info["symbols"]))
            
            # Get account balance
            balance = self.client.futures_account_balance()
            logging.info("API REQUEST: futures_account_balance()")
            logging.info("API RESPONSE: %s", balance)
            
            return {
                "ping": ping,
                "symbols": len(info["symbols"]),
                "balance": balance
            }
        except Exception as e:
            logging.error("Connectivity check failed: %s", e)
            raise
    
    def place_market_order(self, symbol, side, quantity):
        """Place a market order"""
        try:
            logging.info("API REQUEST: place_market_order - Symbol: %s, Side: %s, Quantity: %s", 
                        symbol, side, quantity)
            
            order = self.client.futures_create_order(
                symbol=symbol.upper(),
                side=side.upper(),
                type=ORDER_TYPE_MARKET,
                quantity=quantity,
            )
            
            logging.info("API RESPONSE: %s", order)
            return order
            
        except Exception as e:
            logging.error("Market order failed: %s", e)
            raise
    
    def place_limit_order(self, symbol, side, quantity, price, time_in_force="GTC"):
        """Place a limit order"""
        try:
            logging.info("API REQUEST: place_limit_order - Symbol: %s, Side: %s, Quantity: %s, Price: %s", 
                        symbol, side, quantity, price)
            
            order = self.client.futures_create_order(
                symbol=symbol.upper(),
                side=side.upper(),
                type=ORDER_TYPE_LIMIT,
                quantity=quantity,
                price=price,
                timeInForce=time_in_force,
            )
            
            logging.info("API RESPONSE: %s", order)
            return order
            
        except Exception as e:
            logging.error("Limit order failed: %s", e)
            raise
    
    def get_order_status(self, symbol, order_id):
        """Get order status"""
        try:
            logging.info("API REQUEST: get_order_status - Symbol: %s, OrderID: %s", symbol, order_id)
            
            order = self.client.futures_get_order(
                symbol=symbol.upper(),
                orderId=order_id
            )
            
            logging.info("API RESPONSE: %s", order)
            return order
            
        except Exception as e:
            logging.error("Get order status failed: %s", e)
            raise

def main():
    """Main CLI function"""
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol", help="Trading pair, e.g. BTCUSDT")
    parser.add_argument("--side", choices=["BUY", "SELL"], help="Order side")
    parser.add_argument("--type", choices=["MARKET", "LIMIT"], help="Order type")
    parser.add_argument("--quantity", type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Order price (required for LIMIT orders)")
    parser.add_argument("--check", action="store_true", help="Test connectivity & account")
    
    args = parser.parse_args()
    
    try:
        # Initialize bot
        bot = BasicBot(API_KEY, API_SECRET, testnet=True)
        
        # Test connectivity
        if args.check:
            result = bot.test_connectivity()
            print(json.dumps(result, indent=2))
            return
        
        # Validate required arguments for trading
        if not all([args.symbol, args.side, args.type, args.quantity]):
            parser.error("--symbol, --side, --type, and --quantity are required for placing orders")
        
        # Place orders
        if args.type == "MARKET":
            result = bot.place_market_order(args.symbol, args.side, args.quantity)
        elif args.type == "LIMIT":
            if not args.price:
                parser.error("--price is required for LIMIT orders")
            result = bot.place_limit_order(args.symbol, args.side, args.quantity, args.price)
        
        # Output order details
        print(json.dumps(result, indent=2))
        print(f"\nOrder Status: {result.get('status')}")
        print(f"Order ID: {result.get('orderId')}")
        print(f"Executed Quantity: {result.get('executedQty')}")
        
    except Exception as e:
        logging.error("Application error: %s", e)
        print(json.dumps({"error": str(e)}, indent=2))
        sys.exit(1)

if __name__ == "__main__":
    main()