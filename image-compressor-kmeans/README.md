# Image Compressor KMeans

K-Means color quantization se image ko kam colors mein compress karta hai aur size saving batata hai.

## Features
- Color quantization (16 colors)
- Before/after size comparison
- Quality vs compression tradeoff

## Tech
Python, scikit-learn, Pillow, NumPy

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
