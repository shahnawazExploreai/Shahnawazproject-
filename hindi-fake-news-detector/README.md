# Hindi Fake News Detector

WhatsApp forwards aur clickbait headlines India mein fake news ka sabse bada source hain. Ye project Hindi/Hinglish headline ko **real ya fake** classify karta hai aur clickbait signals bhi dikhata hai.

## Features
- TF-IDF (1-2 grams) + Logistic Regression
- Clickbait signal features: shocking, secret, leak, muft, OTP, turant jaise shabd
- Har prediction ke saath wajah (signals) — explainable AI

## Tech
Python, scikit-learn, SciPy

## How to run
```bash
pip install -r requirements.txt
python main.py
python main.py "Muft paisa milega click karo"
```

## Example output
```
[FAKE] conf=0.81 signals=['shocking', 'secret', 'leak', 'muft', 'click', 'turant'] | Shocking secret leak muft paisa click karein turant
[REAL] conf=0.72 signals=[] | Mausam vibhag ne kal baarish ki chetavni di
```

## Future scope
- PIB fact-check dataset par training
- Source credibility scoring
- WhatsApp forward checker bot
