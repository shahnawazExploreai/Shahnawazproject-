
# News Summarizer Hindi - extractive summarization
import re
from sklearn.feature_extraction.text import TfidfVectorizer

NEWS = """Mumbai mein monsoon ki pehli tez baarish se kai ilaakon mein paani bhar gaya.
Local train services do ghante tak prabhavit rahi aur yatriyon ko pareshani hui.
Mausam vibhag ne agle teen din tak bhaari baarish ki chetavni jaari ki hai.
BMC ne nagrikon se ghar par rehne aur zaroori kaam par hi bahar nikalne ki appeal ki.
Schoolon mein kal chhutti ghoshit kar di gayi hai.
Airport par kuch flights bhi deri se chal rahi hain.
Prashasan ne rahat dalon ko taiyaar rakha hai aur helpline number jaari kiya hai."""

def summarize(text, top_n=3):
    sentences = [s.strip() for s in re.split(r'(?<=[.!?])\s+', text.replace('\n', ' ')) if len(s.strip()) > 20]
    vec = TfidfVectorizer()
    matrix = vec.fit_transform(sentences)
    scores = matrix.sum(axis=1).A1
    ranked = sorted(range(len(sentences)), key=lambda i: scores[i], reverse=True)[:top_n]
    return [sentences[i] for i in sorted(ranked)]

def demo():
    lines = ['News Summarizer Hindi:', 'Summary:']
    for s in summarize(NEWS):
        lines.append(f'  - {s}')
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
