# Thumbnail CTR Predictor

YouTube par views ka sabse bada factor thumbnail hota hai. Ye tool thumbnail image ke visual features analyze karke **CTR score (0-100)** predict karta hai aur improvement tips deta hai.

## Features
- Image features: brightness, contrast, saturation, edge density (text/detail), warm color ratio, center focus
- Random Forest regressor, high-CTR thumbnail patterns par based synthetic dataset (600 samples)
- Har kamzor feature ke liye actionable tip

## Tech
Python, scikit-learn, Pillow, NumPy

## How to run
```bash
pip install -r requirements.txt
python main.py                 # sample thumbnail par demo
python main.py my_thumb.jpg    # apne thumbnail par
```

## Example output
```
Model trained on 600 synthetic thumbnails | test MAE: 5.0 CTR points
Predicted CTR score: 54.8 / 100
TIP: edge/text density kam hai (0.08) - isse badhao
```

## Future scope
- Real channel analytics data se training
- Face detection aur expression scoring
- A/B thumbnail comparison mode
