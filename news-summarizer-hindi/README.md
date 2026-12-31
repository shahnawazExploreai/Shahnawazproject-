# News Summarizer Hindi

Lambi Hindi/Hinglish news ko 2-3 line ki summary mein badalta hai extractive summarization se.

## Features
- TF-IDF sentence ranking
- Hinglish news support
- Headline generation from top sentence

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
