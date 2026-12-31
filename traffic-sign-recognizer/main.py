
# Traffic Sign Recognizer
# Classical computer vision: generated Indian traffic signs (stop, no entry,
# speed limit, turn left/right, pedestrian crossing) ko color/shape features
# + template matching se classify karta hai. Koi deep learning nahi - pure CV.
import numpy as np
from PIL import Image, ImageDraw
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

rng = np.random.default_rng(3)
SIGNS = ['stop', 'no_entry', 'speed_40', 'turn_left', 'turn_right', 'pedestrian']

def draw_sign(sign, size=96, jitter=True):
    img = Image.new('RGB', (size, size), (200, 200, 200))
    d = ImageDraw.Draw(img)
    j = (lambda: int(rng.integers(-4, 5))) if jitter else (lambda: 0)
    cx, cy = size//2 + j(), size//2 + j()
    if sign == 'stop':
        pts = [(cx + 38*np.cos(a), cy + 38*np.sin(a)) for a in np.linspace(0, 2*np.pi, 9)[:-1] + 0.39]
        d.polygon(pts, fill=(200, 30, 30), outline=(255, 255, 255))
        d.rectangle([cx-22, cy-6, cx+22, cy+6], fill=(255, 255, 255))
    elif sign == 'no_entry':
        d.ellipse([cx-38, cy-38, cx+38, cy+38], fill=(200, 30, 30))
        d.rectangle([cx-28, cy-7, cx+28, cy+7], fill=(255, 255, 255))
    elif sign == 'speed_40':
        d.ellipse([cx-38, cy-38, cx+38, cy+38], fill=(255, 255, 255), outline=(200, 30, 30), width=9)
        d.rectangle([cx-18, cy-14, cx-4, cy+14], fill=(20, 20, 20))
        d.ellipse([cx+2, cy-14, cx+20, cy+14], outline=(20, 20, 20), width=6)
    elif sign in ('turn_left', 'turn_right'):
        d.ellipse([cx-38, cy-38, cx+38, cy+38], fill=(30, 80, 200))
        s = -1 if sign == 'turn_left' else 1
        x0, x1 = sorted([cx-6, cx + s*22])
        d.rectangle([x0, cy-4, x1, cy+8], fill=(255, 255, 255))
        d.polygon([(cx + s*22, cy-12), (cx + s*22, cy+16), (cx + s*36, cy+2)], fill=(255, 255, 255))
        d.rectangle([cx-6, cy+8, cx+6, cy+26], fill=(255, 255, 255))
    elif sign == 'pedestrian':
        d.polygon([(cx, cy-40), (cx-40, cy+34), (cx+40, cy+34)], fill=(255, 255, 255), outline=(200, 30, 30), width=7)
        d.ellipse([cx-6, cy-18, cx+6, cy-6], fill=(20, 20, 20))
        d.line([(cx, cy-6), (cx-4, cy+10)], fill=(20, 20, 20), width=6)
        d.line([(cx-4, cy+10), (cx-14, cy+26)], fill=(20, 20, 20), width=6)
        d.line([(cx-4, cy+10), (cx+8, cy+24)], fill=(20, 20, 20), width=6)
    noise = (rng.random((size, size, 3)) * 30 - 15).astype(int)
    return Image.fromarray(np.clip(np.asarray(img).astype(int) + noise, 0, 255).astype('uint8'))

def features(img):
    a = np.asarray(img.resize((48, 48))).astype(float) / 255.0
    r, g, b = a[:,:,0], a[:,:,1], a[:,:,2]
    red = ((r > 0.55) & (g < 0.4) & (b < 0.4))
    blue = ((b > 0.45) & (r < 0.4))
    white = ((r > 0.8) & (g > 0.8) & (b > 0.8))
    black = ((r < 0.25) & (g < 0.25) & (b < 0.25))
    left_white = white[:, :24].mean(); right_white = white[:, 24:].mean()
    top_red = red[:24].mean(); bottom_red = red[24:].mean()
    return np.array([red.mean(), blue.mean(), white.mean(), black.mean(),
                     left_white, right_white, top_red, bottom_red,
                     r.mean(), g.mean(), b.mean()])

def train(n_per_class=80):
    X, y = [], []
    for sign in SIGNS:
        for _ in range(n_per_class):
            X.append(features(draw_sign(sign)))
            y.append(sign)
    X, y = np.array(X), np.array(y)
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=3, stratify=y)
    model = RandomForestClassifier(n_estimators=200, random_state=3).fit(Xtr, ytr)
    return model, accuracy_score(yte, model.predict(Xte))

def main():
    model, acc = train()
    print(f'Traffic sign classifier | test accuracy: {acc:.0%}')
    for sign in SIGNS:
        img = draw_sign(sign)
        pred = model.predict([features(img)])[0]
        print(f'Asli sign: {sign:12s} -> Prediction: {pred}')

if __name__ == '__main__':
    main()
