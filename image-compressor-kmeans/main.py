
# Image Compressor - K-Means color quantization
import io
import numpy as np
from PIL import Image
from sklearn.cluster import KMeans

def sample_image():
    rng = np.random.default_rng(2)
    x = np.linspace(0, 1, 320)
    img = np.zeros((240, 320, 3), dtype='uint8')
    img[:,:,0] = (x[None, :] * 255).astype('uint8')
    img[:,:,1] = (np.linspace(0, 1, 240)[:, None] * 200).astype('uint8')
    img[:,:,2] = 128
    noise = rng.integers(-25, 25, img.shape)
    return Image.fromarray(np.clip(img.astype(int) + noise, 0, 255).astype('uint8'))

def compress(img, k=16):
    pixels = np.asarray(img).reshape(-1, 3)
    km = KMeans(n_clusters=k, n_init=6, random_state=0).fit(pixels)
    centers = km.cluster_centers_.astype('uint8')
    compressed = centers[km.labels_].reshape(np.asarray(img).shape)
    return Image.fromarray(compressed)

def png_size(img):
    buf = io.BytesIO()
    img.save(buf, format='PNG')
    return len(buf.getvalue())

def demo():
    img = sample_image()
    lines = ['Image Compressor (K-Means quantization):',
             f'  Original PNG size: {png_size(img)/1024:.1f} KB']
    for k in [64, 16, 8]:
        comp = compress(img, k)
        size = png_size(comp)
        saving = (1 - size/png_size(img)) * 100
        lines.append(f'  {k} colors: {size/1024:.1f} KB (saving {saving:.0f}%)')
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
