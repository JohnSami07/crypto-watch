# Crypto Watch

This is my first Python project. It fetches **live crypto prices** from the free CoinGecko API (no API key needed).  
It runs in the terminal and works with symbols like `btc`, `eth`, `sol`, `doge`, `xrp`.

## Setup

1) Open this folder in **VS Code**.

2) (Optional) Create & activate a virtual environment

**Windows**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux**
```bash
python3 -m venv venv
source venv/bin/activate
```

3) Install the one dependency
```bash
pip install -r requirements.txt
```

## Run
**Windows**
```bash
python app.py
```

**Mac/Linux**
```bash
python3 app.py
```

When prompted, try:
```
Enter coins: btc,eth,sol
Convert to currency: usd
```

## Notes
- Supported symbols out of the box: **btc, eth, sol, doge, xrp** (you can add more in `COINS` in `app.py`).
- If you get a network error, run again; free APIs sometimes rate-limit briefly.
