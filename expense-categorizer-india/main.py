
# Expense Categorizer India - transaction text classifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from collections import Counter

DATA = [
    ('SWIGGY order payment', 'khana'), ('ZOMATO food delivery', 'khana'),
    ('chai wala tapri', 'khana'), ('IRCTC train ticket', 'travel'),
    ('OLA cab ride', 'travel'), ('petrol pump fuel', 'travel'),
    ('JIO recharge', 'bills'), ('bijli bill payment', 'bills'),
    ('broadband wifi bill', 'bills'), ('AMAZON shopping order', 'shopping'),
    ('FLIPKART purchase', 'shopping'), ('kapde ki dukaan', 'shopping'),
    ('medical store dawai', 'health'), ('doctor fees clinic', 'health'),
    ('school fees payment', 'education'), ('online course fees', 'education'),
]

def train():
    texts = [t for t, _ in DATA]; labels = [l for _, l in DATA]
    return Pipeline([('tfidf', TfidfVectorizer()), ('nb', MultinomialNB())]).fit(texts, labels)

def demo():
    model = train()
    txns = [('SWIGGY biryani order', 350), ('IRCTC Delhi ticket', 1450),
            ('JIO recharge monthly', 299), ('AMAZON headphones', 1999),
            ('medical store dawai', 480), ('OLA cab airport', 620)]
    lines = ['Expense Categorizer India:']
    totals = Counter()
    for desc, amount in txns:
        cat = model.predict([desc])[0]
        totals[cat] += amount
        lines.append(f'  Rs {amount:5d} | {desc:22s} -> {cat}')
    lines.append('Category totals: ' + ', '.join(f'{c}=Rs{v}' for c, v in totals.most_common()))
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
