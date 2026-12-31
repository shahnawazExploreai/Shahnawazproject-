
# Loan Eligibility Checker
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

rng = np.random.default_rng(30)

def generate(n=1000):
    income = rng.lognormal(10.8, 0.6, n)        # monthly Rs
    credit = rng.normal(720, 70, n)
    existing_emi = income * rng.uniform(0, 0.6, n)
    loan_amount = rng.lognormal(13.5, 0.7, n)
    job_years = rng.uniform(0, 15, n)
    emi_ratio = existing_emi / income
    logit = -4 + 0.012*(credit-650) + 0.00002*income - 4.5*emi_ratio + 0.12*job_years
    p = 1 / (1 + np.exp(-logit))
    y = (rng.random(n) < p).astype(int)
    return np.column_stack([income, credit, existing_emi, loan_amount, job_years]), y

def train():
    X, y = generate()
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=30)
    model = LogisticRegression(max_iter=1000).fit(Xtr, ytr)
    return model, accuracy_score(yte, model.predict(Xte))

def demo():
    model, acc = train()
    lines = [f'Loan Eligibility Checker (accuracy {acc:.0%}):']
    people = [('Achi profile', [85000, 780, 8000, 1500000, 6]),
              ('Kamzor profile', [32000, 640, 16000, 1200000, 1]),
              ('Average profile', [55000, 720, 12000, 1000000, 3])]
    for name, feats in people:
        p = float(model.predict_proba([feats])[0][1])
        lines.append(f'  {name}: approval probability {p:.0%}')
    lines.append('Tip: credit score 750+ aur EMI income ke 40% se kam rakho')
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
