
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from main import match, find_skills

def test_match():
    r = match('Python machine learning sql', 'Need python sql docker')
    assert 'python' in r['matched_skills']
    assert 'docker' in r['missing_skills']
    assert 0 <= r['match_percent'] <= 100

if __name__ == '__main__':
    test_match(); print('All tests passed')
