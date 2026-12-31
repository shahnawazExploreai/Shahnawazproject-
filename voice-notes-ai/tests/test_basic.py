
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from main import summarize, action_items, keywords

TEXT = ('Video strategy par baat hui aur plan final hua. '
        'Shahnawaz ko kal tak thumbnail banana hai. '
        'Audio quality sudharni hai kyunki awaaz low thi.')

def test_pipeline():
    assert len(summarize(TEXT, 2)) == 2
    assert any('thumbnail' in a for a in action_items(TEXT))
    assert 'video' in keywords(TEXT)

if __name__ == '__main__':
    test_pipeline(); print('All tests passed')
