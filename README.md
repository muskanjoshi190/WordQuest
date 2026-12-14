# WordQuest – Number Guessing Game & Word Analyzer

**WordQuest** combines an engaging number guessing game with a practical text analysis tool. Play a randomized challenge, track your score, or discover the most frequently used words in a text file through a polished desktop interface.

## Features
- Random number guessing game with attempt tracking, hints, and scoring.
- Best-score tracker and replay-friendly experience.
- Text-file analysis with total words, unique words, and top 10 frequent words.
- Case-insensitive counting with punctuation handling.
- Friendly validation and error messages for invalid guesses and missing files.
- Desktop GUI and menu-driven command-line interface.
- Automated tests for game rules, scoring, and text analysis.

## Technology
Python 3.10+, Tkinter, `random`, `collections.Counter`, and `unittest`. No third-party packages are required.

## Getting Started
Launch the desktop application:
```bash
python app.py
```
On Windows, you can also double-click `run_app.bat`.

Run the terminal version:
```bash
python cli.py
```

## Using the Word Analyzer
1. Open the **Word Counter** tab.
2. Select **Browse files** and choose a UTF-8 `.txt` file.
3. Select **Analyze text**.
4. Review total words, unique words, and the top 10 words.

A sample text file is included in `samples/sample.txt`.

## Game Rules & Scoring
- The game chooses one random integer from 1 to 100 at the start of each round.
- Players have up to 7 valid guesses.
- Each guess receives a “too high” or “too low” hint.
- A correct first guess earns 100 points; each incorrect guess reduces the score by 10.
- The score never falls below zero.

## Run Automated Tests
```bash
python -m unittest discover -s tests -v
```

## Project Structure
```text
WordQuest/
├── app.py
├── cli.py
├── game.py
├── word_counter.py
├── README.md
├── requirements.txt
├── run_app.bat
├── run_cli.bat
├── samples/sample.txt
└── tests/test_project.py
```

## Implementation Notes
Game and text-analysis logic are separated into reusable modules. Text files are opened with UTF-8 encoding and a context manager. Missing files and decoding errors are handled gracefully. Word frequency is calculated with `collections.Counter`.

---
**WordQuest – Play Smart. Discover More.**
