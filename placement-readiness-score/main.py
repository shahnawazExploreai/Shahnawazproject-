
# Placement Readiness Score
WEIGHTS = {'dsa': 0.30, 'projects': 0.25, 'cgpa': 0.15, 'communication': 0.15, 'aptitude': 0.15}
TIPS = {
    'dsa': 'Roz 2 DSA problems LeetCode par karo',
    'projects': '2-3 achhe GitHub projects banao aur README likho',
    'cgpa': 'CGPA 7.5+ rakho, bohot companies cutoff rakhti hain',
    'communication': 'Roz English mein 15 min bolne ki practice karo',
    'aptitude': 'Aptitude ke liye IndiaBIX se roz practice karo',
}

def readiness(profile):
    # profile values 0-100 scale par
    score = sum(profile[k] * w for k, w in WEIGHTS.items())
    weak = sorted(profile, key=lambda k: profile[k])[:2]
    level = 'placement ready' if score >= 75 else 'lagbhag ready' if score >= 55 else 'mehnat chahiye'
    return round(score, 1), level, weak

def demo():
    profile = {'dsa': 55, 'projects': 80, 'cgpa': 72, 'communication': 60, 'aptitude': 50}
    score, level, weak = readiness(profile)
    lines = ['Placement Readiness Score:',
             f'  Score: {score}/100 ({level})',
             '  Kamzor areas aur action plan:']
    for w in weak:
        lines.append(f'    - {w} ({profile[w]}/100): {TIPS[w]}')
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
