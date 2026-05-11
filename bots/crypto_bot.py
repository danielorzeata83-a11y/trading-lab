import ccxt
import pandas as pd

exchange = ccxt.kraken()

symbol = "BTC/USD"
timeframe = "1m"

ohlcv = exchange.fetch_ohlcv(symbol, timeframe, limit=100)

df = pd.DataFrame(
    ohlcv,
    columns=["timestamp", "open", "high", "low", "close", "volume"]
)

df["ema_20"] = df["close"].ewm(span=20).mean()

last_price = df["close"].iloc[-1]
last_ema = df["ema_20"].iloc[-1]

print("=" * 50)
print("Trading Lab Scanner")
print("=" * 50)

print("Symbol:", symbol)
print("Price:", round(last_price, 2))
print("EMA20:", round(last_ema, 2))

if last_price > last_ema:
    print("Signal: BULLISH 🚀")
elif last_price < last_ema:
    print("Signal: BEARISH 📉")
else:
    print("Signal: NEUTRAL")

print("=" * 50)
