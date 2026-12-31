# Crop Disease Advisor

Kisaan leaf ki photo se bimari pehchan sake aur Hindi mein ilaaj ki salah pa sake — is idea ka ML demo.

## Features
- Color/texture feature extraction (green dominance, white powder ratio, rust spot ratio)
- Random Forest classifier, 4 classes: healthy, leaf blight, powdery mildew, rust
- Har bimari ke liye Hindi treatment advice

## Tech
Python, scikit-learn, Pillow, NumPy

## How to run
```bash
pip install -r requirements.txt
python main.py              # synthetic demo
python main.py leaf.jpg     # apni leaf photo
```

## Example output
```
Model trained on synthetic leaves | test accuracy: 100%
Asli: rust            -> Prediction: rust            (98%) | Narangi-bhoore dhabbe (rust). Propiconazole spray karein.
```

## Note
Demo synthetic images par hai. Production ke liye PlantVillage jaise asli dataset par CNN train karna hoga.

## Future scope
- PlantVillage dataset + CNN (MobileNet)
- Mobile app for farmers, offline mode
- Mausam ke hisaab se spray timing advice
