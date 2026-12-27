# COMM ON IN
# VIDEO LINK: https://youtu.be/TEaGiScKbsE
# GAME LINK: https://comm-on-in-1.onrender.com/
#### Description:

## How to Play
1. You are given 3 clues that share a common physical part, property, or material (e.g., `APPLE`, `TOMATO`, `CHERRY` → `SEED`).
2. Two of the three clues start hidden as mystery boxes.
3. You have **3 guesses**. Each wrong guess turns red, disables that input, and reveals the next clue.
4. On your 3rd and final attempt, fill-in-the-blank letter hints appear to help you solve it.

## Tech Stack
- **Backend:** Python, Flask, Gunicorn
- **Database:** SQLite (`project.db`) with `cs50` SQL library
- **Frontend:** HTML5, CSS3, Vanilla JavaScript
- **Hosting:** Render

## Key Features
- **250+ curated word sets** stored in SQLite and managed via `word_set.py`
- **Zero-reload gameplay** handled client-side in JavaScript on a single `GET` route
- **Interactive 3-slide "How to Play" modal** with smooth slide-fade transitions
- **Responsive monochrome UI** with semantic red/green feedback states
