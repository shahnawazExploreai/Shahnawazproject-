
# Exam Marks Predictor
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

rng = np.random.default_rng(44)
FEATURES = ['study_hours', 'attendance_pct', 'sleep_hours', 'revisions', 'mock_score']

def generate(n=800):
    study = rng.uniform(1, 10, n)
    attendance = rng.uniform(40, 100, n)
    sleep = rng.uniform(4.5, 9, n)
    revisions = rng.integers(0, 6, n)
    mock = np.clip(30 + 5*study + rng.normal(0, 10, n), 0, 100)
    marks = (18 + 4.2*study + 0.22*attendance + 1.8*sleep + 2.5*revisions
             + 0.25*mock + rng.normal(0, 5, n))
    X = np.column_stack([study, attendance, sleep, revisions, mock])
    return X, np.clip(marks, 5, 100)

def train():
    X, y = generate()
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=44)
    model = RandomForestRegressor(n_estimators=200, random_state=44).fit(Xtr, ytr)
    return model, mean_absolute_error(yte, model.predict(Xte))

def demo():
    model, mae = train()
    lines = [f'Exam Marks Predictor (MAE {mae:.1f} marks):']
    students = [('Mehnati student', [7, 92, 7.5, 4, 78]),
                ('Average student', [4, 75, 7, 2, 58]),
                ('Kam padhai wala', [1.5, 55, 5.5, 0, 35])]
    for name, feats in students:
        marks = float(model.predict([feats])[0])
        lines.append(f'  {name}: predicted marks {marks:.0f}/100')
    importance = sorted(zip(FEATURES, model.feature_importances_), key=lambda x: -x[1])
    lines.append('Sabse important factor: ' + importance[0][0])
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
