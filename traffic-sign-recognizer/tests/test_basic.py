
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from main import train, features, draw_sign

def test_classifier():
    model, acc = train(n_per_class=40)
    assert acc > 0.8
    assert features(draw_sign('stop')).shape == (11,)

if __name__ == '__main__':
    test_classifier(); print('All tests passed')
