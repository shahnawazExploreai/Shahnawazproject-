# Password Strength Checker

Password ki strength entropy, patterns aur common-password list se check karke score aur sudhaar ke sujhav deta hai.

## Features
- Entropy calculation
- Common pattern detection (123, qwerty, naam, saal)
- Crack-time estimate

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
