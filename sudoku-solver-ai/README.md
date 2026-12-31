# Sudoku Solver AI

Backtracking + constraint propagation se koi bhi Sudoku puzzle seconds mein solve karta hai.

## Features
- Backtracking search
- MRV heuristic (sabse kam options wala cell pehle)
- Puzzle difficulty by empty cells

## Tech
Python (standard library)

## How to run
```bash
pip install -r requirements.txt
python main.py
python tests/test_basic.py
```

## Example output
Run `python main.py` — demo output console par print hoga. Apna input dene ke liye code mein `demo()` ke samples badlein ya functions import karke use karein.

## Future scope
- Bada real-world dataset jodna
- Web UI (Streamlit/Flask) banana
- Model ko API ke roop mein deploy karna
