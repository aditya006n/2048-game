
from flask import Flask, render_template, request, jsonify, session

import game

app = Flask(__name__)

app.secret_key = "replace-this-with-a-long-random-secret"


# Get the current game board
def get_board():

    if "matrix" not in session:
        session["matrix"] = game.create_matrix()

    return session["matrix"]


# Homepage
@app.route("/")
def home():

    get_board()

    return render_template("index.html")


# Start a new game
@app.route("/api/new", methods=["POST"])
def new_game():

    session["matrix"] = game.create_matrix()

    return jsonify({
        "board": session["matrix"],
        "game_over": False,
        "won": False
    })


# Move the tiles
@app.route("/api/move", methods=["POST"])
def move_tiles():

    data = request.get_json(silent=True) or {}

    direction = data.get("direction")

    matrix = get_board()

    # Prevent moves after game over
    if not game.check_gamemoves(matrix):
        return jsonify({
            "board": matrix,
            "moved": False,
            "game_over": True,
            "won": game.check_win(matrix)
        })

    moved, valid = game.make_move(matrix, direction)

    if not valid:
        return jsonify({
            "error": "Invalid direction"
        }), 400

    session["matrix"] = matrix

    return jsonify({
        "board": matrix,
        "moved": moved,
        "game_over": not game.check_gamemoves(matrix),
        "won": game.check_win(matrix)
    })


if __name__ == "__main__":
    app.run(debug=True)
