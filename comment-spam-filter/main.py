
# Comment Spam Filter - Naive Bayes + pattern features
import re
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from scipy.sparse import hstack, csr_matrix

DATA = [
    ('bhai video bohot badhiya hai', 'ham'), ('thumbnail mast hai', 'ham'),
    ('next episode kab aayega', 'ham'), ('kahani dil ko chhu gayi', 'ham'),
    ('audio quality acchi hai is baar', 'ham'), ('editing superb hai', 'ham'),
    ('muft paisa kamao link par click karo', 'spam'),
    ('ghar baithe 5000 roz kamao whatsapp karo', 'spam'),
    ('free recharge ke liye number bhejo', 'spam'),
    ('subscribe karo main bhi karunga sub4sub', 'spam'),
    ('telegram par aao paisa double hoga', 'spam'),
    ('ye link kholo gift milega jaldi', 'spam'),
]

def pattern_features(texts):
    rows = []
    for t in texts:
        rows.append([
            1 if re.search(r'http|www\.|\.com|\.in', t) else 0,
            1 if re.search(r'\d{10}', t) else 0,
            sum(w in t.lower() for w in ['muft','free','paisa','kamao','link','whatsapp','telegram']),
        ])
    return np.array(rows, dtype=float)

class SpamFilter:
    def fit(self):
        texts = [t for t, _ in DATA]; labels = [l for _, l in DATA]
        self.vec = TfidfVectorizer()
        X = hstack([self.vec.fit_transform(texts), csr_matrix(pattern_features(texts))])
        self.clf = MultinomialNB().fit(X, labels)
        return self
    def predict(self, text):
        X = hstack([self.vec.transform([text]), csr_matrix(pattern_features([text]))])
        return self.clf.predict(X)[0]

def demo():
    f = SpamFilter().fit()
    samples = ['video bohot mast hai bhai', 'muft paisa kamao whatsapp par link bhejo',
               'next episode ka intezaar hai', 'free gift ke liye click karo jaldi']
    lines = ['Comment Spam Filter:']
    for s in samples:
        lines.append(f'  [{f.predict(s).upper():4s}] {s}')
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
