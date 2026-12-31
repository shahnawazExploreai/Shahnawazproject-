
# College FAQ Chatbot - TF-IDF retrieval
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

FAQS = [
    ('admission kaise milega admission process', 'Admission online form se hota hai. 12th ke marks par merit list banti hai, June mein form khulta hai.'),
    ('fees kitni hai course ki fees', 'BCA ki fees Rs 45,000/year hai. Scholarship SC/ST/OBC aur merit students ke liye available hai.'),
    ('hostel hai kya hostel fees', 'Haan, boys aur girls dono hostel hain. Hostel + mess Rs 60,000/year hai.'),
    ('placement hota hai kya job', 'Pichle saal 78% placement hua. TCS, Infosys aur local startups aati hain.'),
    ('scholarship kaise milegi', 'Merit scholarship 85%+ marks par milti hai. Government scholarship ke liye income certificate chahiye.'),
    ('library timing kya hai', 'Library subah 8 se raat 10 baje tak khulti hai, exam time mein 24x7.'),
    ('exam kab hote hain semester', 'Semester exam December aur May mein hote hain.'),
]

class FAQBot:
    def __init__(self):
        self.vec = TfidfVectorizer()
        self.matrix = self.vec.fit_transform([q for q, _ in FAQS])
    def answer(self, question):
        sims = cosine_similarity(self.vec.transform([question]), self.matrix)[0]
        best = int(sims.argmax())
        if sims[best] < 0.15:
            return 'Maaf kijiye, ye samajh nahi aaya. Admission, fees, hostel ya placement par poochhiye.'
        return FAQS[best][1]

def demo():
    bot = FAQBot()
    lines = ['College FAQ Chatbot:']
    for q in ['fees kitni hai bhai', 'hostel milega kya', 'placement ka kya scene hai', 'cricket team hai kya']:
        lines.append(f'  Q: {q}\n  A: {bot.answer(q)}')
    return '\n'.join(lines)

if __name__ == '__main__':
    print(demo())
