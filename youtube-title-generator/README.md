# YouTube Title Generator

Topic se click-worthy YouTube titles generate karta hai aur har title ko curiosity, keyword aur length par score karta hai.

## Features
- Template-based title generation (Hindi + English)
- CTR-style scoring: curiosity words, numbers, length
- Ranked title suggestions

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
