
# Hindi Phrase Translator - phrase dictionary based
HINGLISH_TO_ENGLISH = {
    'aap kaise ho': 'how are you', 'mera naam': 'my name is',
    'shukriya': 'thank you', 'bohot badhiya': 'very good',
    'kal milte hain': 'see you tomorrow', 'mujhe samajh nahi aaya': 'I did not understand',
    'ye kitne ka hai': 'how much is this', 'mujhe madad chahiye': 'I need help',
    'video accha hai': 'the video is good', 'phir milenge': 'see you again',
    'dhyaan se suno': 'listen carefully', 'jaldi karo': 'hurry up',
}
ENGLISH_TO_HINGLISH = {v: k for k, v in HINGLISH_TO_ENGLISH.items()}

def translate(text, dictionary):
    low = text.lower().strip()
    # Longest phrase pehle match karo
    for phrase in sorted(dictionary, key=len, reverse=True):
        if phrase in low:
            low = low.replace(phrase, dictionary[phrase])
    return low

def demo():
    lines = ['Hindi Phrase Translator:']
    for s in ['aap kaise ho', 'bohot badhiya video accha hai', 'mujhe madad chahiye']:
        lines.append(f'  {s}  ->  {translate(s, HINGLISH_TO_ENGLISH)}')
    for s in ['thank you', 'see you tomorrow']:
        lines.append(f'  {s}  ->  {translate(s, ENGLISH_TO_HINGLISH)}')
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
