# UPI Fraud Detector

UPI fraud India ki sabse badi digital problem hai. Ye project transaction patterns se fraud detect karta hai — bina labeled data ke, anomaly detection se.

## Features
- Synthetic UPI transaction generator (normal + fraud patterns)
- Isolation Forest anomaly detection
- Rule-based explainable flags: raat ka transaction, bada amount, burst pattern
- Precision/recall report

## Tech
Python, scikit-learn, NumPy

## How to run
```bash
pip install -r requirements.txt
python main.py
```

## Example output
```
              precision    recall  f1-score
       fraud       1.00      1.00      1.00
  Rs 7,478 | hour 0:00 | new_payee=True | burst=10 | flags=['raat ka transaction', 'bada amount', ...]
```

## Future scope
- Real-time streaming detection
- User-wise behavior profiling
- Graph-based mule account detection
