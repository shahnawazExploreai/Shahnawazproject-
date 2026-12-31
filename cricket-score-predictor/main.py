
# Cricket Score Predictor - T20 final score
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

rng = np.random.default_rng(21)

def simulate(n=1000):
    overs = rng.uniform(5, 19, n)
    run_rate = rng.uniform(5.5, 11, n)
    score = overs * run_rate
    wickets = np.clip(rng.poisson(overs / 4), 0, 9)
    last5 = rng.uniform(25, 75, n)  # last 5 overs runs
    remaining = 20 - overs
    # Final: bache overs mein run rate wickets ke hisaab se ghata hai
    future_rr = run_rate * (1 - 0.05*wickets) * rng.uniform(0.85, 1.2, n)
    final = score + remaining * future_rr
    X = np.column_stack([overs, score, wickets, run_rate, last5])
    return X, final

def train():
    X, y = simulate()
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=21)
    model = RandomForestRegressor(n_estimators=200, random_state=21).fit(Xtr, ytr)
    return model, mean_absolute_error(yte, model.predict(Xte))

def predict(model, overs, score, wickets, last5=45):
    rr = score / overs
    return float(model.predict([[overs, score, wickets, rr, last5]])[0])

def demo():
    model, mae = train()
    lines = [f'Cricket Score Predictor T20 (MAE {mae:.0f} runs):']
    for overs, score, wkts in [(10, 95, 2), (15, 140, 4), (18, 175, 6), (12, 80, 5)]:
        final = predict(model, overs, score, wkts)
        lines.append(f'  {overs} overs mein {score}/{wkts} -> final score prediction: {final:.0f}')
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
