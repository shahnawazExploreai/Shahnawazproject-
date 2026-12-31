
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from main import train

def test_fake_detection():
    m = train()
    assert m.predict('Shocking secret leak muft click turant')['verdict'] == 'fake'
    assert m.predict('ISRO ne satellite launch kiya')['verdict'] == 'real'

if __name__ == '__main__':
    test_fake_detection(); print('All tests passed')
