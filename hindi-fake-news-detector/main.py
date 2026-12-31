
# Hindi Fake News Detector
# Hindi/Hinglish headlines ki credibility classify karta hai: real vs fake.
# Features: TF-IDF words + clickbait signals (shocking, secret, muft, click, leak...).
import csv, os, re, sys
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from scipy.sparse import hstack, csr_matrix

DATA = os.path.join(os.path.dirname(__file__), 'data', 'headlines.csv')
CLICKBAIT = ['shocking','secret','leak','click','muft','free','guarantee','viral',
             'delete hone se pehle','koi nahi batayega','turant','otp','100 percent',
             'raat bhar','ameer','chhupa']

def clickbait_features(texts):
    rows = []
    for t in texts:
        low = t.lower()
        hits = sum(1 for w in CLICKBAIT if w in low)
        exclaim = low.count('!')
        caps = sum(1 for c in t if c.isupper()) / max(len(t), 1)
        rows.append([hits, exclaim, caps])
    return np.array(rows, dtype=float)

def load_data():
    rows = list(csv.DictReader(open(DATA, encoding='utf-8')))
    return [r['headline'] for r in rows], [r['label'] for r in rows]

class FakeNewsDetector:
    def fit(self, texts, labels):
        self.vec = TfidfVectorizer(ngram_range=(1, 2))
        X = hstack([self.vec.fit_transform(texts), csr_matrix(clickbait_features(texts))])
        self.clf = LogisticRegression(max_iter=1000).fit(X, labels)
        return self
    def predict(self, text):
        X = hstack([self.vec.transform([text]), csr_matrix(clickbait_features([text]))])
        proba = self.clf.predict_proba(X)[0]
        classes = list(self.clf.classes_)
        label = classes[int(proba.argmax())]
        signals = [w for w in CLICKBAIT if w in text.lower()]
        return {'headline': text, 'verdict': label,
                'confidence': round(float(proba.max()), 3),
                'clickbait_signals': signals}

def train():
    texts, labels = load_data()
    return FakeNewsDetector().fit(texts, labels)

def main():
    model = train()
    samples = sys.argv[1:] or [
        'ISRO ka naya mission safal raha',
        'Shocking secret leak muft paisa click karein turant',
        'WhatsApp message viral sarkar muft paisa degi OTP bhejo',
        'Mausam vibhag ne kal baarish ki chetavni di',
    ]
    for s in samples:
        r = model.predict(s)
        print(f"[{r['verdict'].upper():4s}] conf={r['confidence']:.2f} signals={r['clickbait_signals']} | {r['headline']}")

if __name__ == '__main__':
    main()
