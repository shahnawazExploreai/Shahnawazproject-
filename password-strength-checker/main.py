
# Password Strength Checker
import math, re

COMMON = {'password','123456','qwerty','india123','shahnawaz','iloveyou','admin','welcome'}

def check(pw):
    score, tips = 0, []
    if len(pw) >= 8: score += 20
    else: tips.append('kam se kam 8 characters rakho')
    if len(pw) >= 12: score += 15
    if re.search(r'[A-Z]', pw): score += 15
    else: tips.append('bada akshar (A-Z) jodo')
    if re.search(r'[a-z]', pw): score += 10
    if re.search(r'\d', pw): score += 15
    else: tips.append('number jodo')
    if re.search(r'[^A-Za-z0-9]', pw): score += 15
    else: tips.append('symbol (@#$%) jodo')
    if pw.lower() in COMMON:
        score = min(score, 10); tips.append('ye bohot common password hai, badlo')
    if re.search(r'(123|abc|qwerty|111|000)', pw.lower()):
        score -= 15; tips.append('123/abc jaisa pattern mat rakho')
    if re.search(r'(19|20)\d\d', pw):
        score -= 10; tips.append('janm saal mat rakho')
    score = max(0, min(100, score))
    charset = sum([26 if re.search(r'[a-z]', pw) else 0, 26 if re.search(r'[A-Z]', pw) else 0,
                   10 if re.search(r'\d', pw) else 0, 32 if re.search(r'[^A-Za-z0-9]', pw) else 0])
    entropy = round(len(pw) * math.log2(max(charset, 1)), 1)
    level = 'mazboot' if score >= 75 else 'theek-thaak' if score >= 50 else 'kamzor'
    return {'score': score, 'level': level, 'entropy_bits': entropy, 'tips': tips}

def demo():
    lines = ['Password Strength Checker:']
    for pw in ['shahnawaz123', 'Mera@Video2026!', 'xK9#mQ2$vL8p']:
        r = check(pw)
        lines.append(f"  {pw:16s} score={r['score']}/100 ({r['level']}) entropy={r['entropy_bits']} bits tips={r['tips']}")
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
