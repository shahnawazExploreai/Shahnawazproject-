# Stock Trend Forecaster

Moving average aur linear regression se stock price trend forecast karta hai synthetic NSE-style data par.

## Features
- Synthetic price series generation
- SMA crossover signal
- Linear regression 7-day forecast

## Tech
Python, scikit-learn, NumPy

## How to run
```bash
pip install -r requirements.txt
python main.py
python tests/test_basic.py
```

## Example output
Run `python main.py` — demo output console par print hoga. Apna input dene ke liye code mein `demo()` ke samples badlein ya functions import karke use karein.

## Future scope
- Bada real-world dataset jodna
- Web UI (Streamlit/Flask) banana
- Model ko API ke roop mein deploy karna
