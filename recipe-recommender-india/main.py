
# Recipe Recommender India - ingredient matching
RECIPES = [
    ('Paneer Butter Masala', {'paneer','tamatar','makhan','cream','garam masala','adrak'}),
    ('Aloo Paratha', {'aata','aloo','hari mirch','dhaniya','ghee'}),
    ('Dal Tadka', {'dal','ghee','lehsun','jeera','tamatar'}),
    ('Biryani', {'chawal','dahi','pyaaz','kesar','garam masala','mirchi'}),
    ('Chole Bhature', {'chole','aata','pyaaz','tamatar','amchur'}),
    ('Masala Dosa', {'chawal','urad dal','aloo','sarson','kadi patta'}),
    ('Rajma Chawal', {'rajma','chawal','pyaaz','tamatar','garam masala'}),
    ('Palak Paneer', {'palak','paneer','cream','lehsun','garam masala'}),
    ('Poha', {'poha','moongfali','pyaaz','haldi','nimbu','kadi patta'}),
    ('Khichdi', {'chawal','moong dal','ghee','haldi','jeera'}),
    ('Butter Chicken', {'chicken','makhan','cream','tamatar','garam masala'}),
    ('Aloo Gobi', {'aloo','gobhi','haldi','adrak','garam masala'}),
]

def recommend(available, top_n=4):
    available = {a.lower() for a in available}
    scored = []
    for name, ingredients in RECIPES:
        matched = ingredients & available
        score = len(matched) / len(ingredients)
        scored.append((score, name, sorted(ingredients - available)))
    return sorted(scored, reverse=True)[:top_n]

def demo():
    fridge = ['paneer', 'tamatar', 'cream', 'garam masala', 'aloo', 'aata', 'ghee', 'dhaniya']
    lines = ['Recipe Recommender India:', 'Fridge mein hai: ' + ', '.join(fridge)]
    for score, name, missing in recommend(fridge):
        lines.append(f'  {name}: {score:.0%} match | missing: {", ".join(missing) or "kuch nahi, bana lo!"}')
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
