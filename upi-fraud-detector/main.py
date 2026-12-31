
# UPI Fraud Detector
# Synthetic UPI transactions par anomaly detection (Isolation Forest) +
# rule-based signals. Fraud patterns: raat ko bade amount, naye payee ko
# baar-baar chhote test transactions, achanak amount spike.
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.metrics import classification_report

rng = np.random.default_rng(11)

def generate(n_normal=900, n_fraud=60):
    # Features: [amount, hour, is_new_payee, txns_last_hour, amount_vs_avg_ratio]
    normal = np.column_stack([
        rng.lognormal(5.5, 1.0, n_normal),          # amount ~ Rs 50-2000
        rng.integers(7, 23, n_normal),              # din ke hours
        rng.random(n_normal) < 0.15,
        rng.integers(0, 4, n_normal),
        rng.lognormal(0, 0.5, n_normal),
    ])
    fraud = np.column_stack([
        rng.lognormal(9.0, 0.8, n_fraud),           # bade amount
        rng.choice([0,1,2,3,23], n_fraud),          # raat ko
        np.ones(n_fraud),
        rng.integers(5, 15, n_fraud),               # burst
        rng.lognormal(2.2, 0.6, n_fraud),           # avg se bohot zyada
    ])
    X = np.vstack([normal, fraud])
    y = np.array([0]*n_normal + [1]*n_fraud)
    idx = rng.permutation(len(X))
    return X[idx], y[idx]

def rule_flags(txn):
    amount, hour, new_payee, burst, ratio = txn
    flags = []
    if hour <= 4 or hour >= 23: flags.append('raat ka transaction')
    if amount > 10000: flags.append('bada amount')
    if new_payee and burst >= 5: flags.append('naye payee ko burst transactions')
    if ratio > 8: flags.append('aam amount se bohot zyada')
    return flags

def main():
    X, y = generate()
    split = int(len(X) * 0.75)
    Xtr, Xte, ytr, yte = X[:split], X[split:], y[:split], y[split:]
    model = IsolationForest(contamination=0.06, random_state=11).fit(Xtr)
    pred = (model.predict(Xte) == -1).astype(int)
    print('=== UPI Fraud Detector (Isolation Forest) ===')
    print(classification_report(yte, pred, target_names=['normal', 'fraud'], zero_division=0))
    print('Sample flagged transactions:')
    shown = 0
    for txn, p, actual in zip(Xte, pred, yte):
        if p == 1 and shown < 5:
            print(f"  Rs {txn[0]:,.0f} | hour {int(txn[1])}:00 | new_payee={bool(txn[2])} "
                  f"| burst={int(txn[3])} | flags={rule_flags(txn)} | actual={'FRAUD' if actual else 'normal'}")
            shown += 1

if __name__ == '__main__':
    main()
