from cs50 import SQL
from flask import Flask, render_template

app = Flask(__name__)
db = SQL("sqlite:///project.db")

@app.route("/", methods=["GET"])

# POST route is not needed because javascript handles the input logic and website is just one page.

def index():
    query = db.execute("SELECT * FROM words ORDER BY RANDOM() LIMIT 1")
    row = query[0]

    return render_template(
        "index.html",
        firstWord=row["firstWord"],
        secondWord=row["secondWord"],
        thirdWord=row["thirdWord"],
        guessWord=row["guessWord"].upper()
    )
