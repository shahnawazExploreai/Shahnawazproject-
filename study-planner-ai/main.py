
# Study Planner AI
# Marks, difficulty aur last revision ke basis par priority score nikal kar
# spaced-repetition study plan banata hai. Kam marks + zyada difficulty +
# purani revision = zyada priority.
import csv, os, sys
from datetime import date, timedelta

DATA = os.path.join(os.path.dirname(__file__), 'data', 'subjects.csv')
# Spaced repetition intervals (din): 1, 3, 7, 14, 30
INTERVALS = [1, 3, 7, 14, 30]

def priority_score(marks, difficulty, days_since):
    weakness = (100 - marks) / 100          # kam marks = zyada weakness
    diff = difficulty / 5
    forgetting = min(days_since / 21, 1.0)  # 3 hafte mein lagbhag bhool jate hain
    return round(0.45*weakness + 0.30*diff + 0.25*forgetting, 3)

def load_topics(path=DATA):
    rows = list(csv.DictReader(open(path, encoding='utf-8')))
    for r in rows:
        r['marks_percent'] = float(r['marks_percent'])
        r['difficulty'] = int(r['difficulty'])
        r['days_since_revision'] = int(r['days_since_revision'])
        r['priority'] = priority_score(r['marks_percent'], r['difficulty'], r['days_since_revision'])
    return sorted(rows, key=lambda r: r['priority'], reverse=True)

def make_plan(topics, hours_per_day=4, days=7, start=None):
    start = start or date.today()
    plan = []
    queue = list(topics)
    for d in range(days):
        day_topics, used = [], 0
        # Har din sabse zyada priority wale topics, hours limit tak
        for t in list(queue):
            session = 1.0 if t['priority'] < 0.6 else 1.5
            if used + session <= hours_per_day:
                day_topics.append((t, session))
                used += session
                queue.remove(t)
            if used >= hours_per_day:
                break
        if not day_topics and queue:
            t = queue.pop(0)
            day_topics.append((t, hours_per_day))
        plan.append((start + timedelta(days=d), day_topics))
        if not queue:
            # Sab cover ho gaya to revision cycle shuru
            queue = list(topics)
    return plan

def revision_dates(start=None):
    start = start or date.today()
    return [start + timedelta(days=i) for i in INTERVALS]

def main():
    topics = load_topics(sys.argv[1] if len(sys.argv) > 1 else DATA)
    print('=== Priority Ranking (sabse pehle ye padho) ===')
    for t in topics:
        print(f"{t['priority']:.2f}  {t['subject']:10s} {t['topic']:15s} marks={t['marks_percent']:.0f}% difficulty={t['difficulty']}/5")
    print('\n=== 7-Day Study Plan (4 ghante/day) ===')
    for day, sessions in make_plan(topics):
        line = ', '.join(f"{t['subject']}-{t['topic']} ({h}h)" for t, h in sessions)
        print(day.strftime('%a %d %b'), ':', line)
    print('\nSpaced revision dates (har topic ke liye):',
          ', '.join(d.strftime('%d %b') for d in revision_dates()))

if __name__ == '__main__':
    main()
