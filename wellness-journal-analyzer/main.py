
# Wellness Journal Analyzer - Hinglish mood tracking
POS = {'khush','accha','mast','shukriya','sukoon','umeed','behtar','dost','family','kamyabi'}
NEG = {'tension','thakaan','gussa','dukh','akela','pareshani','neend','stress','rona','darr'}

ENTRIES = [
    'Aaj video par accha response aaya bohot khush hoon',
    'Thakaan bohot hai neend bhi kam hui tension hai',
    'Dost ke saath time bitaya sukoon mila',
    'Kaam ka stress hai par umeed hai behtar hoga',
    'Aaj akela feel hua pareshani si hai',
    'Family ke saath khana khaya bohot accha laga shukriya',
    'Naya project shuru kiya umeed aur khushi hai',
]

def mood_score(entry):
    words = set(entry.lower().split())
    return len(words & POS) - len(words & NEG)

def analyze(entries):
    scores = [mood_score(e) for e in entries]
    avg = sum(scores) / len(scores)
    trend = 'behtar ho raha hai' if scores[-3:] and sum(scores[-3:]) > sum(scores[:3]) else 'dhyaan dene ki zaroorat hai'
    stress_words = sorted({w for e in entries for w in e.lower().split() if w in NEG})
    return scores, avg, trend, stress_words

def demo():
    scores, avg, trend, stress = analyze(ENTRIES)
    lines = ['Wellness Journal Analyzer (7 din):']
    for i, (e, s) in enumerate(zip(ENTRIES, scores), 1):
        bar = '+' * max(s, 0) if s >= 0 else '-' * abs(s)
        lines.append(f'  Din {i}: mood {s:+d} {bar} | {e[:45]}...')
    lines.append(f'Average mood: {avg:+.2f} | Trend: {trend}')
    lines.append('Stress words mile: ' + ', '.join(stress))
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
