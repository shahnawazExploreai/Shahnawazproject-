
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from main import priority_score, load_topics, make_plan

def test_priority_and_plan():
    assert priority_score(30, 5, 20) > priority_score(90, 1, 1)
    topics = load_topics()
    assert topics[0]['priority'] >= topics[-1]['priority']
    assert len(make_plan(topics, days=7)) == 7

if __name__ == '__main__':
    test_priority_and_plan(); print('All tests passed')
