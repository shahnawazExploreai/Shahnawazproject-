
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from main import train, diagnose, make_leaf

def test_diagnosis():
    model, acc = train(n_per_class=30)
    assert acc > 0.8
    label, conf, advice = diagnose(model, make_leaf('healthy'))
    assert label in ('healthy', 'powdery_mildew')
    assert advice

if __name__ == '__main__':
    test_diagnosis(); print('All tests passed')
