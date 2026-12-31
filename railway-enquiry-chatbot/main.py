
# Railway Enquiry Chatbot - intent classification
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

DATA = [
    ('train kahan hai status batao', 'status'), ('meri train late hai kya', 'status'),
    ('train kab aayegi platform par', 'status'), ('pnr status check karo', 'pnr'),
    ('ticket confirm hua kya waiting list', 'pnr'), ('seat confirm hai ya nahi', 'pnr'),
    ('ticket book karna hai delhi ke liye', 'booking'), ('train ki ticket kaise book karun', 'booking'),
    ('kal ki train mein seat hai kya', 'booking'), ('refund kab milega ticket cancel', 'refund'),
    ('cancel kiya paisa wapas kab aayega', 'refund'),
]
RESPONSES = {
    'status': 'Train running status: NTES app par live location dekhein.',
    'pnr': 'PNR status IRCTC website/app par 10-digit PNR daal kar check karein.',
    'booking': 'Ticket IRCTC app se book hoti hai. Tatkal subah 10 baje khulta hai.',
    'refund': 'Cancel refund 3-5 working days mein account mein aa jata hai.',
}

def train():
    return Pipeline([('t', TfidfVectorizer()), ('nb', MultinomialNB())]).fit(
        [t for t, _ in DATA], [l for _, l in DATA])

def reply(model, query):
    intent = model.predict([query])[0]
    number = re.search(r'\b\d{5,10}\b', query)
    extra = f' (number mila: {number.group()})' if number else ''
    return intent, RESPONSES[intent] + extra

def demo():
    model = train()
    lines = ['Railway Enquiry Chatbot:']
    for q in ['bhai train 12951 kahan hai status batao', 'pnr 8527419630 confirm hua kya',
              'delhi ke liye ticket book karna hai', 'refund kab milega']:
        intent, ans = reply(model, q)
        lines.append(f'  Q: {q}\n  [{intent}] {ans}')
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
