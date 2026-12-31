
# IPL Win Probability - chase predictor
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

rng = np.random.default_rng(22)

def simulate(n=1200):
    balls_left = rng.integers(6, 115, n)
    wickets_left = rng.integers(1, 11, n)
    req_rr = rng.uniform(4, 16, n)          # required run rate
    cur_rr = rng.uniform(5, 12, n)
    runs_needed = req_rr * balls_left / 6
    # Jeet ki asli probability ka formula (data generation ke liye)
    logit = 2.2 - 0.45*(req_rr - cur_rr) + 0.28*wickets_left - 0.012*balls_left
    p = 1 / (1 + np.exp(-logit))
    y = (rng.random(n) < p).astype(int)
    X = np.column_stack([balls_left, wickets_left, req_rr, cur_rr, runs_needed])
    return X, y

def train():
    X, y = simulate()
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=22)
    model = LogisticRegression(max_iter=1000).fit(Xtr, ytr)
    return model, accuracy_score(yte, model.predict(Xte))

def win_probability(model, runs_needed, balls_left, wickets_left, cur_rr=8.5):
    req_rr = runs_needed / max(balls_left, 1) * 6
    p = model.predict_proba([[balls_left, wickets_left, req_rr, cur_rr, runs_needed]])[0][1]
    return float(p)

def demo():
    model, acc = train()
    lines = [f'IPL Win Probability (model accuracy {acc:.0%}):']
    for runs, balls, wkts in [(45, 30, 6), (20, 12, 3), (80, 36, 8), (10, 6, 2)]:
        p = win_probability(model, runs, balls, wkts)
        lines.append(f'  {runs} runs chahiye {balls} balls mein, {wkts} wickets bache -> jeet ki probability {p:.0%}')
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
