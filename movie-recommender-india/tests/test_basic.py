
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from main import recommend

def test_recommend():
    r = recommend('3 Idiots')
    assert len(r['recommendations']) == 5
    assert all(x['title'] != '3 Idiots' for x in r['recommendations'])
    assert 'error' in recommend('Nonexistent Movie XYZ')

if __name__ == '__main__':
    test_recommend(); print('All tests passed')
