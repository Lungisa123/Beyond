from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
import os
app = Flask(__name__)


@app.route("/", methods = ["POST, GET"])
def index():

    if method.request = "POST":

        if "audio" not in request.files:
            return "no file selected"



    else:
        return render_template("index.html")
