
# Rain Predictor India - monsoon probability
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

rng = np.random.default_rng(23)

def generate(n=1000):
    humidity = rng.uniform(30, 100, n)
    pressure = rng.normal(1008, 8, n)
    temp = rng.uniform(22, 42, n)
    cloud = rng.uniform(0, 100, n)
    wind = rng.uniform(2, 35, n)
    logit = -6 + 0.07*humidity + 0.045*cloud - 0.05*(pressure-1000) - 0.06*temp + 0.03*wind
    p = 1 / (1 + np.exp(-logit))
    y = (rng.random(n) < p).astype(int)
    return np.column_stack([humidity, pressure, temp, cloud, wind]), y

def train():
    X, y = generate()
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=23)
    model = LogisticRegression(max_iter=1000).fit(Xtr, ytr)
    return model, accuracy_score(yte, model.predict(Xte))

def demo():
    model, acc = train()
    lines = [f'Rain Predictor India (accuracy {acc:.0%}):']
    scenarios = [('Mumbai monsoon din', [92, 1002, 29, 90, 18]),
                 ('Delhi garmi ka din', [35, 1005, 41, 10, 12]),
                 ('Lucknow badal wala din', [75, 1006, 33, 65, 10])]
    for name, feats in scenarios:
        p = model.predict_proba([feats])[0][1]
        lines.append(f'  {name}: baarish ki probability {p:.0%}')
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
