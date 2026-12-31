
# Movie Recommender India
# Bollywood/Indian movies ke liye content-based filtering recommender.
# Genre + actors + keywords par TF-IDF cosine similarity.
import csv, os, sys
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DATA = os.path.join(os.path.dirname(__file__), 'data', 'movies.csv')

def load_movies():
    return list(csv.DictReader(open(DATA, encoding='utf-8')))

def build(movies):
    docs = [f"{m['genre']} {m['genre']} {m['actors']} {m['keywords']}" for m in movies]
    vec = TfidfVectorizer()
    matrix = vec.fit_transform(docs)
    return cosine_similarity(matrix)

def recommend(title, movies=None, sim=None, top_n=5):
    movies = movies or load_movies()
    sim = build(movies) if sim is None else sim
    titles = [m['title'].lower() for m in movies]
    if title.lower() not in titles:
        close = [m['title'] for m in movies if title.lower() in m['title'].lower()]
        return {'error': f"'{title}' nahi mili", 'suggestions': close}
    idx = titles.index(title.lower())
    ranked = sorted(enumerate(sim[idx]), key=lambda x: x[1], reverse=True)[1:top_n+1]
    return {'movie': movies[idx]['title'],
            'recommendations': [{'title': movies[i]['title'], 'year': movies[i]['year'],
                                 'genre': movies[i]['genre'], 'rating': movies[i]['rating'],
                                 'similarity': round(float(s), 3)} for i, s in ranked]}

def main():
    movies = load_movies()
    sim = build(movies)
    query = ' '.join(sys.argv[1:]) or '3 Idiots'
    result = recommend(query, movies, sim)
    if 'error' in result:
        print(result['error'], '| Shayad aapka matlab:', result['suggestions'])
        return
    print(f"Agar aapko '{result['movie']}' pasand aayi to ye bhi dekho:")
    for r in result['recommendations']:
        print(f"  {r['title']} ({r['year']}) [{r['genre']}] rating {r['rating']} similarity {r['similarity']}")

if __name__ == '__main__':
    main()
