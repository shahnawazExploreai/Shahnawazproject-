
# Plagiarism Checker Lite
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DOC_A = """Machine learning is a branch of artificial intelligence where computers
learn patterns from data without being explicitly programmed. It is used in
recommendation systems, fraud detection and language translation."""
DOC_B = """Machine learning is a part of artificial intelligence in which computers
learn patterns from data without explicit programming. It is used in
recommendation systems, fraud detection and language translation."""
DOC_C = """Cricket is the most popular sport in India. The Indian team has won
multiple world cups and millions of fans watch every match with passion."""

def shingles(text, k=4):
    words = text.lower().split()
    return {' '.join(words[i:i+k]) for i in range(len(words)-k+1)}

def similarity(a, b):
    vec = TfidfVectorizer()
    matrix = vec.fit_transform([a, b])
    cosine = float(cosine_similarity(matrix[0], matrix[1])[0][0])
    sa, sb = shingles(a), shingles(b)
    jaccard = len(sa & sb) / max(len(sa | sb), 1)
    return round(cosine, 3), round(jaccard, 3)

def demo():
    lines = ['Plagiarism Checker Lite:']
    for name, doc in [('Copy kiya hua assignment', DOC_B), ('Alag topic ka essay', DOC_C)]:
        cosine, jaccard = similarity(DOC_A, doc)
        verdict = 'PLAGIARISM ka shak' if cosine > 0.6 else 'original lagta hai'
        lines.append(f'  {name}: cosine={cosine} shingle-overlap={jaccard} -> {verdict}')
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
