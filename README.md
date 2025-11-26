# Rishika Binance Bot
This project is designed to automate trading using Binance API.


## Features
- Market Orders
- Limit Orders
- Stop-Limit Orders
- OCO Strategy
- TWAP Strategy
- Grid Strategy
- Logging (bot.log)
- CLI execution
- Modular structure

## Setup
pip install -r src/requirements.txt

## Insert Keys
Edit src/config.py

API_KEY = "xxxx"
API_SECRET = "yyyy"

## Run Commands

### Market
python src/cli.py market --symbol BTCUSDT --side BUY --qty 0.001

### Limit
python src/cli.py limit --symbol BTCUSDT --side BUY --qty 0.001 --price 26000

### Stop Limit
python src/cli.py stop --symbol BTCUSDT --side SELL --qty 0.001 --stop_price 25000 --price 24900

### TWAP
python src/cli.py twap --symbol BTCUSDT --side BUY --qty 0.01 --intervals 10 --sleep 5

### OCO
python src/cli.py oco --symbol BTCUSDT --qty 0.001 --target 26500 --stop_price 25500

## Logs
All events stored in bot.log

## Report
Include:
- Screenshots of terminal output
- Order IDs
- Error logs
