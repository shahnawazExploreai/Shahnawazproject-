# Hinglish Sentiment Analyzer

Indian YouTube/Instagram comments aksar Roman Hindi (Hinglish) mein hote hain, jahan English sentiment tools fail ho jaate hain. Ye project Hinglish comments ka **sentiment (positive/negative/neutral)** aur **emotion (joy, anger, sadness, fear, confusion)** detect karta hai.

## Features
- Lexicon-based Hinglish scoring (badhiya, bakwaas, mast jaise shabd)
- TF-IDF (1-2 grams) + Logistic Regression classifier
- Emotion detection alag lexicon se
- Lexicon + ML hybrid: dono disagree karein to lexicon tie-break karta hai

## Tech
Python, scikit-learn

## How to run
```bash
pip install -r requirements.txt
python main.py
python main.py "bhai thumbnail bohot mast hai"
```

## Example output
```
Training comments: 24 | 3-fold CV accuracy: 0.46
[POSITIVE] emotion=joy      conf=0.55 | bhai video bohot badhiya hai maza aa gaya
[NEGATIVE] emotion=anger    conf=0.50 | audio bohot low hai awaaz nahi aa rahi gussa aa raha hai
```

## Data
`data/comments.csv` mein 24 labeled Hinglish comments hain. Asli use ke liye apne channel ke comments export karke dataset bada karein.

## Future scope
- Bada Hinglish dataset (10k+ comments)
- Transformer model (MuRIL / IndicBERT) fine-tuning
- YouTube API se live comment analysis dashboard
