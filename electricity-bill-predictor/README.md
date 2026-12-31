# Electricity Bill Predictor

AC, fridge, fan aur usage hours se mahine ka bijli bill predict karta hai Indian slab rates ke saath.

## Features
- Appliance-wise unit calculation
- Slab-wise bill computation
- Regression model on synthetic households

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
