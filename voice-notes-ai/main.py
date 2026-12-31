
# Voice Notes AI
# Meeting/voice notes ke text se extractive summary, action items aur keywords.
# Optional: agar openai-whisper installed ho to audio file bhi transcribe karta hai,
# warna text file se chalta hai (koi API key nahi chahiye).
import os, re, sys
from collections import Counter
from sklearn.feature_extraction.text import TfidfVectorizer

ACTION_PATTERNS = [r'kal tak', r'friday tak', r'bhejna hai', r'banane hain', r'banana hai',
                   r'upload honge', r'upload karna', r'ready rakhna', r'dhyan dena hai',
                   r'karna hai', r'seekhna hai', r'plan bana']
STOP = set('hai hain ka ki ke ko mein aur par bhi se ne ye woh ek do tak liye hoga hui hua kar karke is us bhi'.split())

def split_sentences(text):
    parts = re.split(r'(?<=[.!?])\s+', text.replace('\n', ' '))
    return [p.strip() for p in parts if len(p.strip()) > 15]

def summarize(text, top_n=3):
    sentences = split_sentences(text)
    if len(sentences) <= top_n:
        return sentences
    vec = TfidfVectorizer()
    matrix = vec.fit_transform(sentences)
    scores = matrix.sum(axis=1).A1
    ranked = sorted(range(len(sentences)), key=lambda i: scores[i], reverse=True)[:top_n]
    return [sentences[i] for i in sorted(ranked)]

def action_items(text):
    items = []
    for s in split_sentences(text):
        if any(re.search(p, s.lower()) for p in ACTION_PATTERNS):
            items.append(s)
    return items

def keywords(text, top_n=8):
    words = [w for w in re.findall(r'[a-z]+', text.lower()) if w not in STOP and len(w) > 3]
    return [w for w, _ in Counter(words).most_common(top_n)]

def transcribe_audio(path):
    try:
        import whisper
    except ImportError:
        raise SystemExit('Audio ke liye: pip install openai-whisper (ya text file dein)')
    return whisper.load_model('base').transcribe(path)['text']

def main():
    base = os.path.dirname(__file__)
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(base, 'data/sample_notes.txt')
    if path.lower().endswith(('.mp3', '.wav', '.m4a')):
        text = transcribe_audio(path)
    else:
        text = open(path, encoding='utf-8').read()
    print('=== SUMMARY ===')
    for s in summarize(text):
        print('-', s)
    print('\n=== ACTION ITEMS ===')
    for s in action_items(text):
        print('[ ]', s)
    print('\nKeywords:', ', '.join(keywords(text)))

if __name__ == '__main__':
    main()
