# Traffic Sign Recognizer

Self-driving aur driver-assist systems ki neev: traffic sign pehchanna. Ye project bina deep learning ke, classical computer vision features se 6 Indian traffic signs classify karta hai.

## Features
- Procedurally generated sign images (stop, no entry, speed 40, turn left/right, pedestrian)
- Color/shape features: red/blue/white/black ratios, left-right asymmetry
- Random Forest classifier

## Tech
Python, scikit-learn, Pillow, NumPy

## How to run
```bash
pip install -r requirements.txt
python main.py
```

## Example output
```
Traffic sign classifier | test accuracy: 100%
Asli sign: stop         -> Prediction: stop
Asli sign: turn_left    -> Prediction: turn_left
```

## Future scope
- GTSRB real dataset + CNN
- Live camera detection (OpenCV)
- Hindi signboard OCR
