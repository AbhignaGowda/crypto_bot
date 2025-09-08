# 📈 Binance Futures Trading Bot (Testnet)

A simplified trading bot for **Binance USDT-M Futures Testnet**, built in **Python** with both a **CLI interface** and a **Streamlit UI**.  
This project was developed as part of an internship assignment and demonstrates practical usage of the **Binance Futures API** for placing market and limit orders.

---

## 🚀 Features

- ✅ Connects to **Binance Futures Testnet** (safe, no real money involved)
- ✅ Place **Market** and **Limit** orders (Buy & Sell)
- ✅ View order details and execution status
- ✅ CLI interface for power users
- ✅ Minimal **Streamlit UI** for easier interaction
- ✅ Logging of all API requests, responses, and errors
- ✅ Secure credential handling with `.env`

- <img width="1917" height="882" alt="Screenshot from 2025-09-08 18-23-46" src="https://github.com/user-attachments/assets/e40d6354-237a-4c9e-8079-9097fabcdedb" />
<img width="1917" height="882" alt="Screenshot from 2025-09-08 18-23-56" src="https://github.com/user-attachments/assets/a1b054af-f64e-4ccb-b1b3-6d90e7f5faa1" />
<img width="1917" height="882" alt="Screenshot from 2025-09-08 18-23-46" src="https://github.com/user-attachments/assets/b74f7912-6dc0-455e-81ce-9905472c9163" />





**Bonus Features**
- 🔗 Connection test (ping, exchange info, account balance)
- 📊 Live metrics in Streamlit (symbols, balances)
-

- 🛡️ Error handling with clear messages

---

## 🛠️ Tech Stack

- **Python 3.9+**
- [python-binance](https://python-binance.readthedocs.io/)
- [Streamlit](https://streamlit.io/)
- [dotenv](https://pypi.org/project/python-dotenv/)
- Logging & argparse for CLI

---

## ⚙️ Setup Instructions

1. **Clone the repo**
   ```bash
   git clone https://github.com/your-username/binance-trading-bot.git
   cd binance-trading-bot


2. **Create virtual environment & install dependencies**

python3 -m venv .venv
source .venv/bin/activate   # On Linux/Mac
.venv\Scripts\activate      # On Windows

pip install -r requirements.txt


3. **Create a file named .env in the project root:**

BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_api_secret


🖥️ Usage
🔹 Command-Line Interface (CLI)

Run the bot with different options:

# Check connectivity & account balance
python trading_bot.py --check

# Place a MARKET BUY order for 0.001 BTCUSDT
python trading_bot.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

# Place a LIMIT SELL order for 0.002 BTCUSDT at 50,000 USDT
python trading_bot.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.002 --price 50000


{
  "orderId": 123456789,
  "status": "NEW",
  "executedQty": "0.0",
  "origQty": "0.002",
  "price": "50000"
}


🔹 Streamlit UI

Run the Streamlit frontend:
streamlit run app.py


📂 Project Structure

binance-trading-bot/
├── trading_bot.py     # CLI implementation of the bot
├── app.py             # Streamlit UI
├── requirements.txt   # Dependencies
├── .env.example       # Example environment variables
├── logs/              # Logs for API requests/responses
└── README.md          # Documentation


# All requests, responses, and errors are logged to:

logs/bot.log


⚠️ Disclaimer

This project is for educational purposes only and uses the Binance Testnet.
No real money is involved. Do NOT use your real Binance API keys.
