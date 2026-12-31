# Railway Enquiry Chatbot

Train status, PNR, ticket booking jaise railway sawalon ka intent pehchan kar jawab deta hai.

## Features
- Intent classification (Naive Bayes)
- Train number / PNR extraction
- Hinglish queries support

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
