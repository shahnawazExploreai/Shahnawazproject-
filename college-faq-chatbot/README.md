# College FAQ Chatbot

College admission, fees, hostel jaise sawalon ke jawab TF-IDF retrieval se deta hai Hinglish sawalon par bhi.

## Features
- TF-IDF question matching
- Hinglish + English FAQ data
- Confidence threshold with fallback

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
