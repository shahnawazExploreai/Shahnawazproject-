# Comment Spam Filter

YouTube comments mein spam aur scam comments (muft paisa, WhatsApp number, link) Naive Bayes se detect karta hai.

## Features
- Multinomial Naive Bayes classifier
- Spam pattern features: links, phone numbers, paisa words
- Hinglish spam training data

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
