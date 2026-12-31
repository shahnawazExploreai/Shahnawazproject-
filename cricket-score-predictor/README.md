# Cricket Score Predictor

T20 match mein current score, overs aur wickets se final score predict karta hai regression model se.

## Features
- Synthetic T20 innings simulation
- Run-rate + wickets features
- Random Forest final score prediction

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
