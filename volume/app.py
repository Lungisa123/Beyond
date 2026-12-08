from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
import os
app = Flask(__name__)


@app.route("/", methods = ["POST", "GET"])
def index():

    if request.method == "POST":

        if "audio" not in request.files:
            return "No file selected"
        
        audio = request.files["audio"]

        if audio.filename == "":
            return "No file selected"

        if audio.filename.lower().endswith(".wav"):
            filename = secure_filename(audio.filename)
            audio.save(os.path.join("static/", filename))

            return render_template("index.html", filename = filename)

    else:
        return render_template("index.html")
