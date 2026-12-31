# Movie Recommender India

Bollywood aur Indian cinema ke liye content-based movie recommender. Ek film pasand aayi to usi type ki filmein suggest karta hai.

## Features
- 20 iconic Indian movies ka curated dataset
- Genre (double weight) + actors + keywords par TF-IDF
- Cosine similarity ranking with ratings

## Tech
Python, scikit-learn

## How to run
```bash
pip install -r requirements.txt
python main.py                  # 3 Idiots ke liye
python main.py "Andhadhun"
python main.py "Dilwale Dulhania Le Jayenge"
```

## Example output
```
Agar aapko '3 Idiots' pasand aayi to ye bhi dekho:
  Dil Chahta Hai (2001) [comedy drama] rating 8.1 similarity 0.419
  Chhichhore (2019) [comedy drama] rating 8.3 similarity 0.392
```

## Future scope
- 5000+ movies ka dataset (TMDB)
- User ratings se collaborative filtering
- Mood-based recommendation ("aaj emotional feel ho raha hai")
