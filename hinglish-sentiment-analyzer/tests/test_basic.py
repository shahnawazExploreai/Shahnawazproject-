
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from main import train, analyze, detect_emotion, lexicon_score

def test_positive():
    r = analyze(train(), 'video bohot badhiya hai mast maza aa gaya')
    assert r['sentiment'] == 'positive'

def test_emotion():
    assert detect_emotion('gussa aa raha hai') == 'anger'
    assert lexicon_score('mast badhiya') > 0

if __name__ == '__main__':
    test_positive(); test_emotion(); print('All tests passed')
