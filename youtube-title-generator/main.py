
# YouTube Title Generator with scoring
TEMPLATES = [
    '{topic} | Kya Ye Sach Hai? 😱',
    '{topic} Ka Woh Sach Jo Koi Nahi Batata',
    'Maine {topic} Try Kiya | Result Shocking Tha!',
    '{topic} Explained in Hindi | Poori Kahani',
    '5 Baatein {topic} Ke Baare Mein Jo Aap Nahi Jaante',
    '{topic} | Episode 1 | Hindi Series',
    'Kya {topic} Asli Mein Hota Hai? Proof Ke Saath',
    '{topic} Mein Ye Galti Mat Karna!',
]
CURIOSITY = ['sach','shocking','rahasya','secret','proof','galti','koi nahi','kya']

def score_title(title, topic):
    s = 40
    low = title.lower()
    s += sum(8 for w in CURIOSITY if w in low)
    if any(c.isdigit() for c in title): s += 8
    if '?' in title: s += 7
    if topic.lower() in low: s += 10
    if 35 <= len(title) <= 65: s += 10
    elif len(title) > 80: s -= 10
    return min(s, 99)

def generate(topic):
    titles = [t.format(topic=topic) for t in TEMPLATES]
    return sorted(((score_title(t, topic), t) for t in titles), reverse=True)

def demo():
    lines = ['YouTube Title Generator - topic: Black Hole']
    for score, title in generate('Black Hole'):
        lines.append(f'  [{score:2d}/99] {title}')
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
