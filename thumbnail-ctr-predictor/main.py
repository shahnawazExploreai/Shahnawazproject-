
# Thumbnail CTR Predictor
# YouTube thumbnail ki image features se click-through score (0-100) predict karta hai.
# Features: brightness, contrast, color saturation, edge density (text/detail proxy),
# warm color ratio, center focus. Model synthetic dataset par trained hai jismein
# high-CTR thumbnails ke known patterns encode kiye gaye hain.
import os, sys
import numpy as np
from PIL import Image
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

rng = np.random.default_rng(42)

def synthetic_dataset(n=600):
    # Features: [brightness, contrast, saturation, edge_density, warm_ratio, center_focus]
    X = rng.random((n, 6))
    # CTR formula: high contrast + saturation + warm colors + center focus = zyada clicks
    y = (0.22*X[:,1] + 0.20*X[:,2] + 0.18*X[:,4] + 0.16*X[:,5]
         + 0.12*(1-abs(X[:,3]-0.45)*2) + 0.12*(1-abs(X[:,0]-0.55)*2))
    y = np.clip(y*100 + rng.normal(0, 4, n), 1, 99)
    return X, y

def train():
    X, y = synthetic_dataset()
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42)
    model = RandomForestRegressor(n_estimators=200, random_state=42)
    model.fit(Xtr, ytr)
    mae = mean_absolute_error(yte, model.predict(Xte))
    return model, mae

def image_features(path):
    img = Image.open(path).convert('RGB').resize((320, 180))
    a = np.asarray(img).astype(float) / 255.0
    gray = a.mean(axis=2)
    brightness = gray.mean()
    contrast = gray.std() * 2
    saturation = (a.max(axis=2) - a.min(axis=2)).mean() * 1.6
    edges = np.abs(np.diff(gray, axis=1)).mean() + np.abs(np.diff(gray, axis=0)).mean()
    edge_density = min(edges * 6, 1.0)
    warm_ratio = ((a[:,:,0] > 0.55) & (a[:,:,2] < 0.45)).mean()
    center = gray[45:135, 80:240]
    center_focus = min(abs(center.mean() - gray.mean()) * 4 + center.std(), 1.0)
    return np.array([[brightness, min(contrast,1), min(saturation,1),
                      edge_density, warm_ratio, center_focus]])

def make_sample_thumbnail(path):
    # Demo ke liye ek bold thumbnail jaisi image banao
    from PIL import ImageDraw
    img = Image.new('RGB', (1280, 720), (10, 10, 40))
    d = ImageDraw.Draw(img)
    for i in range(720):
        d.line([(0, i), (1280, i)], fill=(10+i//6, 10, 40+i//4))
    d.ellipse([820, 110, 1180, 470], fill=(255, 140, 0))
    d.ellipse([900, 190, 1100, 390], fill=(20, 0, 0))
    d.rectangle([60, 120, 760, 300], fill=(255, 220, 0))
    d.rectangle([60, 340, 640, 500], fill=(255, 255, 255))
    img.save(path)
    return path

def tips(feats):
    names = ['brightness','contrast','saturation','edge/text density','warm colors','center focus']
    out = []
    for name, v in zip(names, feats[0]):
        if v < 0.35:
            out.append(f'{name} kam hai ({v:.2f}) - isse badhao')
    return out or ['Sab features balanced hain, thumbnail strong hai']

def main():
    model, mae = train()
    print(f'Model trained on 600 synthetic thumbnails | test MAE: {mae:.1f} CTR points')
    path = sys.argv[1] if len(sys.argv) > 1 else make_sample_thumbnail(
        os.path.join(os.path.dirname(__file__), 'sample_thumbnail.png'))
    feats = image_features(path)
    score = float(model.predict(feats)[0])
    print(f'Thumbnail: {os.path.basename(path)}')
    print(f'Predicted CTR score: {score:.1f} / 100')
    for t in tips(feats):
        print('TIP:', t)

if __name__ == '__main__':
    main()
