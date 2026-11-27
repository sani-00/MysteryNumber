# THE MYSTERY NUMBER

A small command-line number guessing game written in Python 3.12+.

## Features

- Easy, Medium, and Hard difficulty levels
- A limited number of guesses and TOO LOW / TOO HIGH hints
- A score based on difficulty and unused attempts
- Top-five high scores saved between runs in `data/scores.json`
- Invalid guesses do not use an attempt

## Requirements

- Python 3.12 or newer
- `pytest` and `ruff` for development checks

## Run the game

Open a terminal in the project folder.

**Windows (PowerShell):**

```powershell
py main.py
```

**macOS:**

```bash
python3 main.py
```

You can also run `python main.py` if that command points to Python 3.12+ on your computer.

## Run tests

Install pytest if needed:

```bash
python -m pip install pytest
```

Then run:

```bash
python -m pytest
```

## Check code style

Install Ruff if needed:

```bash
python -m pip install ruff
```

Then run:

```bash
python -m ruff check .
```

## Project structure

```text
MysteryNumber/
├── main.py
├── mystery_number/
│   ├── __init__.py
│   ├── game.py
│   └── scoreboard.py
├── data/
│   └── scores.json
├── tests/
│   └── test_game.py
├── README.md
└── .gitignore
```

## Scoring

- Easy: 10 base points
- Medium: 20 base points
- Hard: 30 base points
- Add 5 points for each unused attempt after a correct guess
- A game that is not won earns 0 points

## Design notes

- `Player` and `Difficulty` are dataclasses for simple data records.
- `NumberGame` owns the secret number and guess-checking rules.
- `ScoreBoard` handles JSON persistence using `pathlib`.
- `attempt_countdown()` is a generator that yields remaining attempts one at a time.
