
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from main import generate, rule_flags

def test_data_and_rules():
    X, y = generate(100, 10)
    assert X.shape == (110, 5) and y.sum() == 10
    flags = rule_flags([20000, 2, 1, 9, 15])
    assert len(flags) == 4

if __name__ == '__main__':
    test_data_and_rules(); print('All tests passed')
