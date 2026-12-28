from flask import Flask, render_template, request
from cs50 import SQL

app = Flask(__name__)
db = SQL("sqlite:///your_database.db")  # keep your existing database filename

@app.route("/")
def index():
    puzzle_id = request.args.get("puzzle", type=int)

    rows = []
    if puzzle_id is not None:
        rows = db.execute(
            "SELECT id, first_word, second_word, third_word, guess_word FROM puzzles WHERE id = ?",
            puzzle_id
        )

    # Fallback to a random puzzle if no ?puzzle= parameter (or invalid ID)
    if not rows:
        rows = db.execute(
            "SELECT id, first_word, second_word, third_word, guess_word FROM puzzles ORDER BY RANDOM() LIMIT 1"
        )

    row = rows[0]

    return render_template(
        "index.html",
        puzzleId=row["id"],
        firstWord=row["first_word"],
        secondWord=row["second_word"],
        thirdWord=row["third_word"],
        guessWord=row["guess_word"],
    )

