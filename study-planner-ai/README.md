# Study Planner AI

Exam ki taiyaari ke liye smart study plan: kaunsa topic pehle padhna hai, ye marks, difficulty aur bhoolne ki speed (forgetting curve) se decide hota hai.

## Features
- Priority score: weakness (kam marks) + difficulty + forgetting
- 7-day plan generator, daily hours limit ke saath
- Spaced repetition revision dates (1, 3, 7, 14, 30 din)

## Tech
Python (standard library only)

## How to run
```bash
python main.py                  # sample subjects
python main.py my_subjects.csv  # apna data
```

## Example output
```
=== Priority Ranking (sabse pehle ye padho) ===
0.83  Maths      Calculus        marks=35% difficulty=5/5
0.75  Chemistry  Organic         marks=40% difficulty=5/5
```

## Future scope
- Mock test scores se auto priority update
- Calendar/reminder integration
- ML se personal forgetting curve seekhna
