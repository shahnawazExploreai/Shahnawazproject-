
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from main import train, image_features, make_sample_thumbnail

def test_model_and_features():
    model, mae = train()
    assert mae < 10
    path = make_sample_thumbnail('/tmp/sample_thumb_test.png')
    feats = image_features(path)
    assert feats.shape == (1, 6)
    score = float(model.predict(feats)[0])
    assert 0 <= score <= 100

if __name__ == '__main__':
    test_model_and_features(); print('All tests passed')
