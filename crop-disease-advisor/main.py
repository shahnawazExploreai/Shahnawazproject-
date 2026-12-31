
# Crop Disease Advisor
# Leaf image ke color/texture features se bimari classify karta hai aur
# Hindi mein ilaaj ki salah deta hai. Demo synthetic leaf images par hai;
# asli photos ke liye features wahi rahenge, dataset badalna hoga.
import os, sys
import numpy as np
from PIL import Image, ImageDraw
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

rng = np.random.default_rng(7)
DISEASES = {
    'healthy': 'Patta swasth hai. Niyamit sinchai aur khaad jaari rakhein.',
    'leaf_blight': 'Leaf blight ke lakshan. Mancozeb spray karein, bimar patte hatayein.',
    'powdery_mildew': 'Safed powder jaisi parat. Sulfur spray karein, hawa ka pravah badhayein.',
    'rust': 'Narangi-bhoore dhabbe (rust). Propiconazole spray karein.',
}
# Har bimari ka color signature: (R,G,B) base + spot color
SIGNATURES = {
    'healthy':        ((40, 140, 40),  (30, 120, 30)),
    'leaf_blight':    ((90, 120, 40),  (120, 80, 30)),
    'powdery_mildew': ((110, 150, 90), (230, 230, 220)),
    'rust':           ((80, 130, 45),  (200, 110, 30)),
}

def make_leaf(disease, size=128):
    base, spot = SIGNATURES[disease]
    img = Image.new('RGB', (size, size), base)
    d = ImageDraw.Draw(img)
    d.ellipse([10, 20, size-10, size-20], fill=tuple(min(c+25, 255) for c in base))
    n_spots = 0 if disease == 'healthy' else int(rng.integers(25, 60))
    for _ in range(n_spots):
        x, y = rng.integers(15, size-15, 2)
        r = rng.integers(3, 10)
        d.ellipse([x-r, y-r, x+r, y+r], fill=spot)
    noise = (rng.random((size, size, 3)) * 24 - 12).astype(int)
    arr = np.clip(np.asarray(img).astype(int) + noise, 0, 255).astype('uint8')
    return Image.fromarray(arr)

def features(img):
    a = np.asarray(img.resize((64, 64))).astype(float) / 255.0
    r, g, b = a[:,:,0], a[:,:,1], a[:,:,2]
    return np.array([
        r.mean(), g.mean(), b.mean(), r.std(), g.std(), b.std(),
        (g > r).mean(),                       # green dominance
        ((r > 0.6) & (g > 0.6) & (b > 0.6)).mean(),  # white powder ratio
        ((r > 0.55) & (g < 0.55) & (b < 0.3)).mean(), # orange/brown spot ratio
        ((r > g) & (r > b)).mean(),           # brownish ratio
    ])

def train(n_per_class=60):
    X, y = [], []
    for disease in DISEASES:
        for _ in range(n_per_class):
            X.append(features(make_leaf(disease)))
            y.append(disease)
    X, y = np.array(X), np.array(y)
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=7, stratify=y)
    model = RandomForestClassifier(n_estimators=200, random_state=7).fit(Xtr, ytr)
    acc = accuracy_score(yte, model.predict(Xte))
    return model, acc

def diagnose(model, img):
    proba = model.predict_proba([features(img)])[0]
    label = model.classes_[int(proba.argmax())]
    return label, float(proba.max()), DISEASES[label]

def main():
    model, acc = train()
    print(f'Model trained on synthetic leaves | test accuracy: {acc:.0%}')
    if len(sys.argv) > 1:
        label, conf, advice = diagnose(model, Image.open(sys.argv[1]).convert('RGB'))
        print(f'Diagnosis: {label} (confidence {conf:.0%})')
        print('Salah:', advice)
    else:
        for disease in DISEASES:
            label, conf, advice = diagnose(model, make_leaf(disease))
            print(f'Asli: {disease:15s} -> Prediction: {label:15s} ({conf:.0%}) | {advice}')

if __name__ == '__main__':
    main()
