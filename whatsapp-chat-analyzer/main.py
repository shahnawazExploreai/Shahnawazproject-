
# WhatsApp Chat Analyzer
import re
from collections import Counter

SAMPLE_CHAT = """31/12/26, 9:00 am - Shahnawaz: bhai video ready hai mast bana hai
31/12/26, 9:01 am - Rahul: wah badhiya kab upload karega
31/12/26, 9:02 am - Shahnawaz: aaj shaam ko thumbnail bhi ready hai
31/12/26, 9:05 am - Priya: audio quality check kar lena pichli baar low thi
31/12/26, 9:06 am - Shahnawaz: is baar awaaz loud hai tension mat lo
31/12/26, 9:10 am - Rahul: episode 2 kab aayega suspense bohot hai
31/12/26, 9:11 am - Priya: haan kahani bohot acchi hai
31/12/26, 9:12 am - Shahnawaz: kal se episode 2 shuru karunga
"""
POS = {'mast','badhiya','wah','accha','acchi','loud','ready','shukriya'}
NEG = {'low','tension','kharab','boring','galat'}

def parse(chat):
    msgs = []
    for line in chat.strip().splitlines():
        m = re.match(r'.*? - ([^:]+): (.*)', line)
        if m:
            msgs.append((m.group(1), m.group(2)))
    return msgs

def analyze(chat):
    msgs = parse(chat)
    users = Counter(u for u, _ in msgs)
    words = Counter(w for _, t in msgs for w in re.findall(r'[a-z]+', t.lower()) if len(w) > 3)
    pos = sum(1 for _, t in msgs for w in t.lower().split() if w in POS)
    neg = sum(1 for _, t in msgs for w in t.lower().split() if w in NEG)
    return {'total': len(msgs), 'users': users, 'common': words.most_common(5),
            'mood': 'positive' if pos > neg else 'negative' if neg > pos else 'neutral'}

def demo():
    r = analyze(SAMPLE_CHAT)
    lines = [f"Total messages: {r['total']}", f"Chat mood: {r['mood']}", 'Sabse active members:']
    lines += [f'  {u}: {c} messages' for u, c in r['users'].most_common()]
    lines.append('Common words: ' + ', '.join(f'{w}({c})' for w, c in r['common']))
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
