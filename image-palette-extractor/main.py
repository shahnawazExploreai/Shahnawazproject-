
# Image Palette Extractor - K-Means dominant colors
import numpy as np
from PIL import Image, ImageDraw
from sklearn.cluster import KMeans

def sample_image(path='/tmp/palette_sample.png'):
    img = Image.new('RGB', (640, 360), (15, 15, 60))
    d = ImageDraw.Draw(img)
    d.ellipse([380, 40, 600, 260], fill=(255, 140, 0))
    d.rectangle([40, 60, 340, 160], fill=(255, 220, 0))
    d.rectangle([40, 200, 280, 300], fill=(230, 30, 40))
    img.save(path)
    return path

def extract_palette(path, k=5):
    img = Image.open(path).convert('RGB').resize((160, 90))
    pixels = np.asarray(img).reshape(-1, 3)
    km = KMeans(n_clusters=k, n_init=10, random_state=0).fit(pixels)
    counts = np.bincount(km.labels_)
    order = np.argsort(-counts)
    palette = []
    for i in order:
        r, g, b = km.cluster_centers_[i].astype(int)
        palette.append((f'#{r:02X}{g:02X}{b:02X}', round(counts[i]/len(pixels)*100, 1)))
    return palette

def demo():
    path = sample_image()
    lines = ['Image Palette Extractor (sample thumbnail):']
    for hexcode, pct in extract_palette(path):
        lines.append(f'  {hexcode}  {pct}%')
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
