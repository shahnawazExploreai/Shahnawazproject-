
# Email Phishing Detector - signal based, explainable
import re

SIGNALS = [
    (r'\botp\b', 30, 'OTP maanga gaya hai'),
    (r'password|pin\b', 25, 'password/PIN maanga gaya hai'),
    (r'account (band|block|suspend)', 25, 'account band ki dhamki'),
    (r'turant|abhi|jaldi|24 ghante', 15, 'jaldbazi ka dabav'),
    (r'muft|free|inaam|lottery|jeeta', 20, 'muft inaam ka lalach'),
    (r'click (karein|karo|here)', 15, 'link click karne ko kaha'),
    (r'bank|kyc|verify', 10, 'bank/KYC ka naam istemal'),
]
SUSPICIOUS_DOMAINS = ['.xyz', '.top', '.click', 'free-', '-offer', 'verify-']

def analyze(subject, body, sender=''):
    text = (subject + ' ' + body).lower()
    score, reasons = 0, []
    for pattern, points, reason in SIGNALS:
        if re.search(pattern, text):
            score += points; reasons.append(reason)
    for d in SUSPICIOUS_DOMAINS:
        if d in sender.lower() or d in text:
            score += 20; reasons.append(f'suspicious domain ({d})'); break
    score = min(score, 100)
    verdict = 'PHISHING' if score >= 50 else 'SUSPICIOUS' if score >= 25 else 'SAFE'
    return {'score': score, 'verdict': verdict, 'reasons': reasons}

def demo():
    emails = [
        ('Account band ho jayega', 'Turant OTP bhejo warna bank account block hoga click karein', 'alert@bank-verify.xyz'),
        ('Meeting kal 10 baje', 'Kal team meeting hai, report ready rakhna', 'boss@company.com'),
        ('Aap lottery jeete hain', 'Muft inaam ke liye abhi click karo', 'winner@free-offer.top'),
    ]
    lines = ['Email Phishing Detector:']
    for subj, body, sender in emails:
        r = analyze(subj, body, sender)
        lines.append(f"  [{r['verdict']:10s}] score={r['score']} | {subj} | wajah: {r['reasons']}")
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
