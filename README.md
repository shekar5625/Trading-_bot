# 🚀 Binance Futures Testnet Trading Bot (Python)

A simple, structured Python CLI application to place **MARKET** and **LIMIT** orders on the Binance Futures **Testnet (USDT-M)**.

---

## 📌 Features

* ✅ Place **MARKET orders**
* ✅ Place **LIMIT orders**
* ✅ Supports both **BUY** and **SELL**
* ✅ CLI-based input using `argparse`
* ✅ Input validation (side, type, quantity, price)
* ✅ Structured project design (modular code)
* ✅ Logging of API requests, responses, and errors
* ✅ Error handling (API issues, invalid inputs)

---

## 🧰 Tech Stack

* Python 3.x
* python-binance
* argparse
* logging
* python-dotenv

---

## 📂 Project Structure

```
trading_bot/
│
├── bot/
│   ├── client.py          # Binance API client
│   ├── orders.py          # Order execution logic
│   ├── validators.py      # Input validation
│   ├── logging_config.py  # Logging setup
│   └── cli.py             # CLI entry point
│
├── logs/
│   └── bot.log            # Log file
│
├── .env                   # API keys (not committed)
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```
git clone <your-repo-link>
cd trading_bot
```

---

### 2. Create Virtual Environment (recommended)

```
python -m venv venv
venv\Scripts\activate     # Windows
```

---

### 3. Install dependencies

```
pip install -r requirements.txt
```

---

### 4. Setup API Keys

Create a `.env` file in the root directory:

```
API_KEY=your_testnet_api_key
API_SECRET=your_testnet_secret_key
```

> ⚠️ Do NOT commit `.env` file to GitHub

---

### 5. Binance Testnet Setup

* Register at: https://testnet.binancefuture.com
* Generate API keys
* Add test USDT balance using faucet

---

## ▶️ How to Run

### 🔹 MARKET Order

```
python bot/cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.02
```

---

### 🔹 LIMIT Order

```
python bot/cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.02 --price 90000
```

---

## 📊 Sample Output

```
✅ Order Success!

Symbol: BTCUSDT
Side: BUY
Type: MARKET
Status: FILLED
Executed Qty: 0.02
Avg Price: 78274.80
Order ID: 13061176207
```

---

## 📝 Logging

Logs are stored in:

```
logs/bot.log
```

Includes:

* API requests
* API responses
* Errors

---

## ⚠️ Assumptions

* Only USDT-M Futures are supported
* Only MARKET and LIMIT orders implemented
* Quantity precision handled manually
* User provides correct symbol format (e.g., BTCUSDT)

---

## ❌ Error Handling

The app handles:

* Invalid inputs (side, type, quantity)
* Missing price for LIMIT orders
* API failures
* Network issues

---

## ⭐ Bonus Improvements (Optional)

* Add Stop-Market / Stop-Limit orders
* Improve CLI using Click/Typer
* Add UI (Streamlit/React)
* Add position tracking

---

## 🏁 Conclusion

This project demonstrates:

* Clean Python project structure
* API integration with Binance Futures
* CLI application design
* Logging and error handling best practices

---
