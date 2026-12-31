
# Hinglish Spell Corrector - edit distance based
DICT = {'video':90,'badhiya':80,'thumbnail':85,'channel':70,'subscribe':75,'comment':72,
        'shukriya':60,'mehnat':65,'kamyabi':55,'doston':68,'aaj':95,'kal':92,'bohot':88,
        'accha':86,'mast':78,'kya':97,'hai':99,'nahi':94,'mujhe':90,'aapka':84,'episode':66,
        'kahani':62,'suspense':58,'dialogue':64,'music':70,'quality':73,'awaaz':67}

def edit_distance(a, b):
    dp = list(range(len(b)+1))
    for i, ca in enumerate(a, 1):
        prev, dp[0] = dp[0], i
        for j, cb in enumerate(b, 1):
            cur = dp[j]
            dp[j] = min(dp[j]+1, dp[j-1]+1, prev + (ca != cb))
            prev = cur
    return dp[-1]

def correct_word(word):
    w = word.lower()
    if w in DICT:
        return w
    best = min(DICT, key=lambda d: (edit_distance(w, d), -DICT[d]))
    return best if edit_distance(w, best) <= 2 else w

def correct_sentence(text):
    return ' '.join(correct_word(w) for w in text.split())

def demo():
    samples = ['vidoe boht badiya hai', 'thumnail accha hai doston', 'episod ki kahni mast hai']
    lines = ['Hinglish Spell Corrector:']
    for s in samples:
        lines.append(f'  {s}  ->  {correct_sentence(s)}')
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
