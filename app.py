import random
from flask import Flask, jsonify

# tiny api that gives back random quotes. good first backend project.
# pip install flask, then python app.py
#   GET /quote          one random quote
#   GET /quotes         all of them
#   GET /quote/<n>      a specific one by index

app = Flask(__name__)

QUOTES = [
    {"text": "Stay hungry, stay foolish.", "author": "Steve Jobs"},
    {"text": "Talk is cheap. Show me the code.", "author": "Linus Torvalds"},
    {"text": "Simplicity is the soul of efficiency.", "author": "Austin Freeman"},
    {"text": "First, solve the problem. Then write the code.", "author": "John Johnson"},
    {"text": "Code is like humor. When you have to explain it, its bad.", "author": "Cory House"},
    {"text": "Make it work, make it right, make it fast.", "author": "Kent Beck"},
]


@app.route("/quote")
def random_quote():
    # just grab a random one
    return jsonify(random.choice(QUOTES))


@app.route("/quotes")
def all_quotes():
    return jsonify(QUOTES)


@app.route("/quote/<int:n>")
def one_quote(n):
    if 0 <= n < len(QUOTES):
        return jsonify(QUOTES[n])
    return jsonify({"error": "out of range"}), 404


if __name__ == "__main__":
    app.run(debug=True)
