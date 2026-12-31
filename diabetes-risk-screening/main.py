
# Diabetes Risk Screening - DEMO ONLY, medical diagnosis nahi hai
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

rng = np.random.default_rng(25)

def generate(n=900):
    age = rng.uniform(21, 75, n)
    bmi = rng.normal(27, 5, n)
    glucose = rng.normal(115, 30, n)
    bp = rng.normal(78, 12, n)
    family = rng.integers(0, 2, n)
    logit = -7 + 0.05*age + 0.11*bmi + 0.028*glucose + 0.015*bp + 0.9*family
    p = 1 / (1 + np.exp(-logit))
    y = (rng.random(n) < p).astype(int)
    return np.column_stack([age, bmi, glucose, bp, family]), y

def train():
    X, y = generate()
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=25)
    model = LogisticRegression(max_iter=1000).fit(Xtr, ytr)
    return model, accuracy_score(yte, model.predict(Xte))

def risk(model, age, bmi, glucose, bp, family):
    p = float(model.predict_proba([[age, bmi, glucose, bp, family]])[0][1])
    level = 'HIGH' if p > 0.65 else 'MEDIUM' if p > 0.35 else 'LOW'
    return p, level

def demo():
    model, acc = train()
    lines = [f'Diabetes Risk Screening DEMO (accuracy {acc:.0%}) - doctor ki salah ka vikalp nahi:',
             ]
    people = [('28 saal, fit', [28, 23, 95, 72, 0]), ('52 saal, overweight, family history', [52, 31, 155, 88, 1]),
              ('40 saal, average', [40, 27, 118, 80, 0])]
    for name, feats in people:
        p, level = risk(model, *feats)
        lines.append(f'  {name}: risk {p:.0%} ({level})')
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
