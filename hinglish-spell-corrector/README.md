# Hinglish Spell Corrector

Roman Hindi shabdon ki spelling theek karta hai edit-distance aur Hinglish dictionary se. Chat aur comment cleaning ke liye useful hai.

## Features
- Levenshtein edit distance
- Hinglish word dictionary with frequency
- Sentence-level correction

## Tech
Python (standard library)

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
