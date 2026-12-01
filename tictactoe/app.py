from flask import Flask, render_template, session, redirect, url_for
from flask_session import Session
from tempfile import mkdtemp
from itertools import cycle
import numpy as np

app = Flask(__name__)

app.config["SESSION_FILE_DIR"] = mkdtemp()
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

@app.route("/")
def index():

    if "board" not in session:
        session["board"] = [[None, None, None], [None, None, None], [None, None, None]]
        session["turn"] = "X"

    return render_template("game.html", game=session["board"], turn=session["turn"])

@app.route("/play/<int:row>/<int:col>")
def play(row, col):
    # update board
    session["board"][row][col] = session["turn"]

    # check if any player won #

    # get diagonals of the matrix
    diag = np.diag( session["board"])
    opp_diag = np.diag(np.fliplr(session["board"]))

    # check diagonals
    if len( set(opp_diag))  <= 1 and None not in opp_diag or len(set(diag)) <= 1 and None not in diag:
        return render_template("game.html", game=session["board"], turn=session["turn"], message = f"Player {session["turn"] } Won")
        
     
    # transpose col into rows
    columns = np.transpose(session["board"]).tolist() 

    # combine lists
    rows = columns + session["board"]

    # go through each row
    for row in rows:
        if None not in row:
            if len(set(row)) <= 1 :
                return render_template("game.html", game=session["board"],  message = f"Player {session["turn"] } Won")

    
    # change turn
    if session["turn"] == "X":
        session["turn"] = "O"
    else:
        session["turn"] = "X"       

    return redirect(url_for("index"))

@app.route("/reset")
def reset():
    # reset board
    session.clear()
    return redirect("/")