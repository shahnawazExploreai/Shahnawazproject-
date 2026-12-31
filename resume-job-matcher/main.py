
# Resume-Job Matcher
# TF-IDF cosine similarity se resume aur job description ka match score,
# matched skills aur missing skills (skill gap) report karta hai.
import os, re, sys
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SKILLS = ['python','machine learning','deep learning','scikit-learn','tensorflow',
          'pytorch','sql','pandas','numpy','nlp','computer vision','git','rest api',
          'docker','aws','statistics','data analysis','excel','power bi','tableau',
          'java','javascript','react','communication','video editing','seo']

def find_skills(text):
    low = text.lower()
    return {s for s in SKILLS if s in low}

def match(resume_text, job_text):
    vec = TfidfVectorizer(stop_words='english')
    matrix = vec.fit_transform([resume_text, job_text])
    score = float(cosine_similarity(matrix[0], matrix[1])[0][0])
    resume_skills, job_skills = find_skills(resume_text), find_skills(job_text)
    matched = sorted(resume_skills & job_skills)
    missing = [s for s in SKILLS if s in (job_skills - resume_skills)]
    skill_score = len(matched) / max(len(job_skills), 1)
    final = round((0.5 * score + 0.5 * skill_score) * 100, 1)
    return {'match_percent': final, 'text_similarity': round(score, 3),
            'matched_skills': matched, 'missing_skills': missing}

def main():
    base = os.path.dirname(__file__)
    resume = open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(base, 'data/sample_resume.txt'), encoding='utf-8').read()
    job = open(sys.argv[2] if len(sys.argv) > 2 else os.path.join(base, 'data/sample_job.txt'), encoding='utf-8').read()
    r = match(resume, job)
    print(f"Overall match: {r['match_percent']}%  (text similarity {r['text_similarity']})")
    print('Matched skills:', ', '.join(r['matched_skills']) or 'none')
    print('Missing skills (seekhne wale):', ', '.join(r['missing_skills']) or 'none')
    if r['missing_skills']:
        print('Suggestion: pehle', r['missing_skills'][0], 'seekho - sabse zyada impact hoga')

if __name__ == '__main__':
    main()
