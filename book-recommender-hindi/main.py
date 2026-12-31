
# Book Recommender Hindi - content based
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

BOOKS = [
    ('Godan', 'Premchand', 'upanyas kisaan garibi gaon samaj'),
    ('Nirmala', 'Premchand', 'upanyas mahila samaj vivah dukh'),
    ('Madhushala', 'Harivansh Rai Bachchan', 'kavita jeevan darshan madira'),
    ('Rashmirathi', 'Ramdhari Singh Dinkar', 'kavita mahabharat karna veer'),
    ('Gunahon Ka Devta', 'Dharamveer Bharati', 'upanyas prem tyag bhavna'),
    ('Raag Darbari', 'Shrilal Shukla', 'upanyas vyangya gaon raajneeti'),
    ('Maila Aanchal', 'Phanishwar Nath Renu', 'upanyas gaon aanchalik samaj'),
    ('Pinjar', 'Amrita Pritam', 'upanyas mahila vibhajan dukh prem'),
    ('Tamas', 'Bhisham Sahni', 'upanyas vibhajan sampradayik hinsa'),
    ('Kamayani', 'Jaishankar Prasad', 'kavita darshan manav bhavna'),
]

def recommend(title, top_n=3):
    docs = [f'{author} {tags} {tags}' for _, author, tags in BOOKS]
    sim = cosine_similarity(TfidfVectorizer().fit_transform(docs))
    titles = [b[0].lower() for b in BOOKS]
    idx = titles.index(title.lower())
    ranked = sorted(enumerate(sim[idx]), key=lambda x: x[1], reverse=True)[1:top_n+1]
    return [(BOOKS[i][0], BOOKS[i][1], round(float(s), 3)) for i, s in ranked]

def demo():
    lines = ['Book Recommender Hindi:']
    for title in ['Godan', 'Madhushala']:
        lines.append(f"  '{title}' pasand aayi to:")
        for name, author, sim in recommend(title):
            lines.append(f'    {name} - {author} (similarity {sim})')
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
