
# English Grammar Coach - common mistakes checker
import re

RULES = [
    (r'\bI am go\b', 'I am going', '"I am" ke baad verb+ing aata hai'),
    (r'\bhe do not\b', 'he does not', '"he/she" ke saath "does" aata hai'),
    (r'\bshe go\b', 'she goes', '"she" ke saath verb mein "s" lagta hai'),
    (r'\bI did not went\b', 'I did not go', '"did" ke baad pehli form (go) aati hai'),
    (r'\bmore better\b', 'better', '"better" khud comparative hai, "more" nahi lagta'),
    (r'\bI am having a car\b', 'I have a car', 'Possession mein "have" aata hai, "having" nahi'),
    (r'\byesterday I go\b', 'yesterday I went', '"yesterday" ke saath past tense'),
    (r'\bme and my friend\b', 'my friend and I', 'Doosre ko pehle, "I" baad mein'),
    (r'\bI no understand\b', 'I do not understand', 'Negative mein "do not" lagta hai'),
    (r'\breturn back\b', 'return', '"return" mein hi "back" ka matlab hai'),
]

def check(sentence):
    fixed, notes = sentence, []
    for pattern, replacement, why in RULES:
        if re.search(pattern, fixed, flags=re.IGNORECASE):
            fixed = re.sub(pattern, replacement, fixed, flags=re.IGNORECASE)
            notes.append(why)
    return fixed, notes

def demo():
    lines = ['English Grammar Coach:']
    for s in ['I am go to college', 'He do not like cricket', 'Yesterday I go to market',
              'This video is more better', 'I am having a car']:
        fixed, notes = check(s)
        lines.append(f'  Galat: {s}\n  Sahi : {fixed}  ({notes[0] if notes else "theek hai"})')
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
