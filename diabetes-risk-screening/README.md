# Diabetes Risk Screening

Age, BMI, glucose, BP jaise factors se diabetes risk score deta hai. Sirf screening demo hai, medical diagnosis nahi.

## Features
- Logistic regression risk model
- Risk category: low/medium/high
- Health disclaimer ke saath

## Tech
Python, scikit-learn, NumPy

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
