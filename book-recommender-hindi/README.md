# Book Recommender Hindi

Hindi sahitya ki kitabon ke liye content-based recommender — ek kitab pasand aayi to usi type ki aur kitabein.

## Features
- TF-IDF content similarity
- Hindi literature dataset
- Genre + theme matching

## Tech
Python, scikit-learn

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
