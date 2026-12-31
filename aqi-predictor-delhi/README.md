# AQI Predictor Delhi

PM2.5, PM10, NO2, SO2 se AQI calculate aur category (Good se Severe) batata hai CPCB formula par.

## Features
- CPCB sub-index formula
- AQI category + health advice
- Pollutant-wise breakdown

## Tech
Python (standard library)

## How to run
```bash
pip install -r requirements.txt
python main.py
python tests/test_basic.py
```

## Example output
Run `python main.py` — demo output console par print hoga. Apna input dene ke liye code mein `demo()` ke samples badlein ya functions import karke use karein.

## Future scope
- Bada real-world dataset jodna
- Web UI (Streamlit/Flask) banana
- Model ko API ke roop mein deploy karna
