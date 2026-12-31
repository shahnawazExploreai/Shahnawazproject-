
# Hinglish Sentiment Analyzer
# Roman Hindi / Hinglish YouTube comments ka sentiment + emotion detect karta hai.
# Approach: lexicon scoring + TF-IDF + Logistic Regression (sample data par trained).
import csv, os, re, sys
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import cross_val_score

DATA = os.path.join(os.path.dirname(__file__), 'data', 'comments.csv')

POS_WORDS = {'badhiya','mast','superb','accha','best','wah','khush','maza','proud','behtar','pasand','zabardast','awesome','great','love'}
NEG_WORDS = {'bakwaas','boring','kharab','galat','waste','low','sharam','gussa','dukh','bekaar','faltu','worst','hate'}
EMOTION_WORDS = {
    'joy': {'khush','maza','mast','wah','badhiya','superb'},
    'anger': {'gussa','bakwaas','sharam','galat'},
    'sadness': {'rona','aansu','dukh','emotional','bechara'},
    'fear': {'darr','suspense','khatra'},
    'confusion': {'samajh','confuse','matlab'},
}

def load_data():
    rows = list(csv.DictReader(open(DATA, encoding='utf-8')))
    return [r['text'] for r in rows], [r['label'] for r in rows]

def train():
    texts, labels = load_data()
    model = Pipeline([('tfidf', TfidfVectorizer(ngram_range=(1, 2))),
                      ('clf', LogisticRegression(max_iter=1000))])
    model.fit(texts, labels)
    return model

def lexicon_score(text):
    words = set(re.findall(r'[a-z]+', text.lower()))
    return len(words & POS_WORDS) - len(words & NEG_WORDS)

def detect_emotion(text):
    words = set(re.findall(r'[a-z]+', text.lower()))
    best, best_hits = 'neutral', 0
    for emotion, vocab in EMOTION_WORDS.items():
        hits = len(words & vocab)
        if hits > best_hits:
            best, best_hits = emotion, hits
    return best

def analyze(model, text):
    proba = model.predict_proba([text])[0]
    classes = list(model.classes_)
    label = classes[int(proba.argmax())]
    confidence = float(proba.max())
    score = lexicon_score(text)
    # Lexicon aur ML disagree karein to lexicon ko tie-breaker banao
    if score >= 2 and label == 'negative':
        label = 'positive'
    elif score <= -2 and label == 'positive':
        label = 'negative'
    return {'text': text, 'sentiment': label, 'confidence': round(confidence, 3),
            'emotion': detect_emotion(text), 'lexicon_score': score}

def main():
    texts, labels = load_data()
    model = train()
    try:
        cv = cross_val_score(Pipeline([('t', TfidfVectorizer(ngram_range=(1,2))),
                                       ('c', LogisticRegression(max_iter=1000))]),
                             texts, labels, cv=3)
        print(f'Training comments: {len(texts)} | 3-fold CV accuracy: {cv.mean():.2f}')
    except Exception:
        print(f'Training comments: {len(texts)}')
    samples = sys.argv[1:] or [
        'bhai video bohot badhiya hai maza aa gaya',
        'audio bohot low hai awaaz nahi aa rahi gussa aa raha hai',
        'kal naya video kab aayega',
        'dil ko chhu gaya rona aa gaya',
    ]
    for s in samples:
        r = analyze(model, s)
        print(f"[{r['sentiment'].upper():8s}] emotion={r['emotion']:8s} conf={r['confidence']:.2f} | {r['text']}")

if __name__ == '__main__':
    main()
