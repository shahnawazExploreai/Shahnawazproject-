
# Essay Feedback AI - readability + vocabulary analysis
import re

ESSAY = """Artificial intelligence is changing India rapidly. From farmers checking
crop diseases on mobile phones to students learning with personal tutors, AI is
reaching every corner of the country. However, this technology also brings
challenges. Many jobs may change, and people must learn new skills to stay
relevant. The government is investing in digital infrastructure and skill
development programs. If used wisely, artificial intelligence can improve
healthcare, education and agriculture for millions of Indians. The future
belongs to those who learn to work with machines instead of fearing them."""

def syllables(word):
    word = word.lower()
    vowels = 'aeiouy'
    count = sum(1 for i, c in enumerate(word) if c in vowels and (i == 0 or word[i-1] not in vowels))
    if word.endswith('e') and count > 1:
        count -= 1
    return max(count, 1)

def analyze(essay):
    sentences = [s for s in re.split(r'[.!?]', essay) if s.strip()]
    words = re.findall(r"[A-Za-z']+", essay)
    avg_sentence = len(words) / max(len(sentences), 1)
    avg_syll = sum(syllables(w) for w in words) / max(len(words), 1)
    flesch = 206.835 - 1.015*avg_sentence - 84.6*avg_syll
    vocab_ratio = len({w.lower() for w in words}) / max(len(words), 1)
    return {'words': len(words), 'sentences': len(sentences),
            'avg_sentence_words': round(avg_sentence, 1),
            'flesch': round(flesch, 1), 'vocab_ratio': round(vocab_ratio, 2)}

def demo():
    r = analyze(ESSAY)
    level = 'asaan' if r['flesch'] > 70 else 'medium' if r['flesch'] > 50 else 'mushkil'
    lines = ['Essay Feedback AI:',
             f"  Words: {r['words']} | Sentences: {r['sentences']} | Avg sentence: {r['avg_sentence_words']} words",
             f"  Readability (Flesch): {r['flesch']} ({level})",
             f"  Vocabulary richness: {r['vocab_ratio']}",
             '  Feedback: ' + ('Bahut badhiya likha hai!' if r['flesch'] > 60 else 'Chhote sentences use karo, padhna asaan hoga')]
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
