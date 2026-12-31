
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from main import demo

def test_demo_runs():
    out = demo()
    assert isinstance(out, str) and len(out) > 20
    assert 'Total messages: 8' in out

if __name__ == '__main__':
    test_demo_runs(); print('All tests passed')
