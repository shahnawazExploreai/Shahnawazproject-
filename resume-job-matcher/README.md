# Resume-Job Matcher

Job apply karne se pehle pata karo ki resume job description se kitna match karta hai, kaunsi skills hain aur kaunsi seekhni hain.

## Features
- TF-IDF + cosine similarity text matching
- 25+ skills ki dictionary se skill extraction
- Matched vs missing skills report with learning suggestion

## Tech
Python, scikit-learn

## How to run
```bash
pip install -r requirements.txt
python main.py                          # sample resume + job
python main.py my_resume.txt job.txt    # apni files
```

## Example output
```
Overall match: 24.1%  (text similarity 0.183)
Matched skills: machine learning, python, scikit-learn
Missing skills (seekhne wale): deep learning, tensorflow, sql, nlp, git, rest api, communication
```

## Future scope
- PDF resume parsing
- Multiple jobs ranking
- Skill seekhne ke liye course recommendations
