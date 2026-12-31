
# Document Scanner Enhancer - adaptive thresholding
import numpy as np
from PIL import Image, ImageDraw

def sample_document():
    img = Image.new('L', (600, 800), 210)
    d = ImageDraw.Draw(img)
    # Uneven lighting gradient (phone photo jaisa)
    arr = np.asarray(img).astype(float)
    gradient = np.linspace(-50, 30, 600)[None, :]
    arr = np.clip(arr + gradient, 0, 255)
    img = Image.fromarray(arr.astype('uint8'))
    d = ImageDraw.Draw(img)
    for i, y in enumerate(range(80, 720, 55)):
        d.rectangle([70, y, 70 + 380 - (i % 3) * 70, y + 16], fill=60)
    return img

def enhance(img, window=31, offset=12):
    a = np.asarray(img).astype(float)
    # Integral image se local mean (fast box blur)
    padded = np.pad(a, window//2, mode='edge')
    integral = padded.cumsum(axis=0).cumsum(axis=1)
    integral = np.pad(integral, ((1, 0), (1, 0)))
    h, w = a.shape
    y1, x1 = np.arange(h), np.arange(w)
    y2, x2 = y1 + window, x1 + window
    total = (integral[np.ix_(y2, x2)] - integral[np.ix_(y1, x2)]
             - integral[np.ix_(y2, x1)] + integral[np.ix_(y1, x1)])
    local_mean = total / (window * window)
    binary = np.where(a < local_mean - offset, 0, 255).astype('uint8')
    return Image.fromarray(binary)

def demo():
    doc = sample_document()
    scanned = enhance(doc)
    arr = np.asarray(scanned)
    text_pct = (arr == 0).mean() * 100
    scanned.save('/tmp/scanned_document.png')
    return ('Document Scanner Enhancer:\n'
            f'  Original: uneven lighting wali photo (gray levels {np.asarray(doc).min()}-{np.asarray(doc).max()})\n'
            f'  Scanned: saaf black-white, text coverage {text_pct:.1f}%\n'
            '  Output saved: /tmp/scanned_document.png')

if __name__ == '__main__':
    print(demo())
