# Email Phishing Detector

Phishing emails ko urgency words, suspicious links, OTP/password maangne jaise signals se pehchanta hai.

## Features
- Signal-based scoring with explanation
- Link aur sender domain analysis
- Hindi/English phishing patterns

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
