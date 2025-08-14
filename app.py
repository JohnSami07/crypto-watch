# app.py
# Interactive crypto price fetcher (CoinGecko, no API key)

import time
import requests

COINS = {
    "btc": "bitcoin",
    "eth": "ethereum",
    "sol": "solana",
    "doge": "dogecoin",
    "xrp": "ripple",
}

def fetch_prices(symbols, vs="usd"):
    ids = [COINS[s.lower()] for s in symbols if s.lower() in COINS]
    if not ids:
        print("No valid symbols given. Try: btc, eth, sol, doge, xrp")
        return

    url = "https://api.coingecko.com/api/v3/simple/price"
    params = {
        "ids": ",".join(ids),
        "vs_currencies": vs,
        "include_24hr_change": "true",
    }

    try:
        r = requests.get(url, params=params, timeout=15)
        r.raise_for_status()
        data = r.json()
    except requests.RequestException as e:
        print("Network/API error:", e)
        return

    print(f"\nPrices ({vs.upper()}):")
    print("-" * 25)
    id_to_symbol = {v: k.upper() for k, v in COINS.items()}

    for cid, info in data.items():
        price = info.get(vs)
        chg = info.get(f"{vs}_24h_change")
        sym = id_to_symbol.get(cid, cid)
        if price is None:
            print(f"{sym:5}  —")
        else:
            print(f"{sym:5}  {price:,.4f}   ({(chg or 0):+.2f}% 24h)")

def interactive():
    print("Type coin symbols like: btc,eth,sol")
    print("Commands: 'q' to quit, or 'watch <sec> <coins>' e.g. 'watch 5 btc,eth'\n")

    last_symbols = ["btc", "eth", "sol"]
    last_vs = "usd"

    while True:
        raw = input("Coins (or command): ").strip()
        if raw.lower() in ("q", "quit", "exit"):
            break

        # Watch mode: repeatedly refresh
        if raw.lower().startswith("watch"):
            parts = raw.split(None, 2)  # ["watch", "5", "btc,eth"]
            if len(parts) < 3:
                print("Use: watch <seconds> <symbols>  e.g., watch 5 btc,eth")
                continue
            try:
                seconds = int(parts[1])
            except ValueError:
                print("Seconds must be a number.")
                continue
            symbols = [s.strip() for s in parts[2].split(",") if s.strip()]
            vs = input("Currency (default usd): ").strip().lower() or "usd"
            print("Press Ctrl+C to stop watching.\n")
            try:
                while True:
                    fetch_prices(symbols, vs)
                    time.sleep(seconds)
            except KeyboardInterrupt:
                print("\nStopped watching.\n")
            continue

        # Normal one-off fetch
        symbols = [s.strip() for s in raw.split(",") if s.strip()] if raw else last_symbols
        vs = input("Currency (default usd): ").strip().lower() or last_vs
        fetch_prices(symbols, vs)
        last_symbols, last_vs = symbols, vs

if __name__ == "__main__":
    interactive()
