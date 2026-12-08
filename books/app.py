from database import db
from flask import Flask, render_template, redirect, request

app = Flask(__name__)


@app.route("/", methods = ["POST", "GET"])
def index():
    return render_template("index.html")