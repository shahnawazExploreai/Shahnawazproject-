# Voice Notes AI

Meeting ya voice notes ko summary, action items aur keywords mein badalta hai — Hinglish notes par bhi kaam karta hai.

## Features
- TF-IDF extractive summarization
- Action item detection (kal tak, bhejna hai, upload hoga jaise patterns)
- Keyword extraction
- Optional Whisper transcription audio files ke liye

## Tech
Python, scikit-learn (optional: openai-whisper)

## How to run
```bash
pip install -r requirements.txt
python main.py                  # sample notes
python main.py my_notes.txt     # apni notes
python main.py recording.mp3    # whisper installed ho to
```

## Example output
```
=== SUMMARY ===
- Black hole long video ko achha response mila isliye next video bhi space topic par hoga.
=== ACTION ITEMS ===
[ ] Shahnawaz ko kal tak thumbnail ke 3 options banane hain.
Keywords: video, thumbnail, upload, audio, client
```

## Future scope
- Abstractive summary (LLM)
- Action items se auto reminder/calendar event
- Hindi Devanagari support
