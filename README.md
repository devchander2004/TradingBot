

TradingBot — Binance Futures Testnet Python Bot

A simplified Python trading bot for **Binance Futures Testnet (USDT-M)**.
It supports **MARKET** and **LIMIT** orders via CLI, with proper input validation, logging, and error handling.

---

Features

* Place **MARKET** and **LIMIT** orders on Binance Futures Testnet.
* Support **BUY** and **SELL** sides.
* CLI interface for easy interaction.
* Structured code with:

  * `client.py` — Binance API wrapper
  * `orders.py` — order placement logic
  * `validators.py` — CLI input validation
  * `logging_config.py` — logs API requests, responses, and errors
* Exception handling for invalid input, API errors, or network failures.
* Logs stored in `trading_bot.log`.

---

Project Structure

```
trading_bot/
│
├─ bot/
│   ├─ __init__.py
│   ├─ client.py           # Binance Futures Testnet client
│   ├─ orders.py           # Order placement logic
│   ├─ validators.py       # Input validation
│   └─ logging_config.py   # Logging configuration
│
├─ cli.py                  # CLI entry point
├─ requirements.txt        # Python dependencies
├─ README.md               # Project documentation
└─ .gitignore              # Ignore sensitive files
```

---

Requirements

 Python 3.9+
 Install dependencies:

```bash
pip install -r requirements.txt
```

**`requirements.txt` example:**

```
python-binance
python-dotenv
```

---

## **Setup**

1. **Clone the repository**

```bash
git clone https://github.com/devchander2004/TradingBot.git
cd TradingBot
```

2. **Create a `.env` file** in the root folder with your Testnet API keys:

```
BINANCE_API_KEY=your_testnet_api_key
BINANCE_SECRET_KEY=your_testnet_secret
```

> ⚠️ **Do not commit `.env`** — it contains sensitive information.

3. **Ensure your API key has:**

* Futures trading permission enabled
* No IP restrictions (or whitelist your IP)

4. **Check your environment:**

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

---

## **Running the Bot (CLI)**

### **MARKET Order Example**

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### **LIMIT Order Example**

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 30000
```

### **CLI Arguments**

| Argument     | Description                  | Required        |
| ------------ | ---------------------------- | --------------- |
| `--symbol`   | Trading pair (e.g., BTCUSDT) | Yes             |
| `--side`     | BUY or SELL                  | Yes             |
| `--type`     | MARKET or LIMIT              | Yes             |
| `--quantity` | Order quantity               | Yes             |
| `--price`    | Required for LIMIT orders    | No (for MARKET) |

---

## **Logging**

* All requests, responses, and errors are logged in `trading_bot.log`.
* Check logs for **order execution details** and debugging.

---

## **Notes / Assumptions**

* Only **Testnet keys** should be used; live keys may risk real funds.
* `.env` file **must not be shared or committed**.
* Prices for LIMIT orders are in USDT.
* MARKET orders execute at the best available price.

---

