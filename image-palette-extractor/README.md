# Image Palette Extractor

Kisi bhi image/thumbnail se dominant colors ka palette nikalta hai K-Means clustering se, hex codes ke saath.

## Features
- K-Means color clustering
- Hex code palette output
- Thumbnail color analysis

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
