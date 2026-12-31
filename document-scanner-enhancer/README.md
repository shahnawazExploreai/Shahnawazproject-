# Document Scanner Enhancer

Phone se li gayi document photo ko scan jaisi saaf black-white image mein badalta hai adaptive thresholding se.

## Features
- Adaptive thresholding (local mean)
- Contrast enhancement
- Synthetic document demo

## Tech
Python, Pillow, NumPy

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
