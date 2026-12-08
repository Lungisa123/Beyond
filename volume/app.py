from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
import os, ctypes
app = Flask(__name__)

# import the C function
volume = ctypes.CDLL("./volume.so")
process = volume.volume_factor

# function input types
process.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.c_float]

# function return type
process.restype = ctypes.c_int

@app.route("/", methods = ["POST", "GET"])
def index():

    if request.method == "POST":

        factor = request.form.get("factor")

        if factor:
            try:
                factor = float(factor)
            except:
                return "incorrect type"

        if "audio" not in request.files:
            return "No file selected"
        
        audio = request.files["audio"]

        if audio.filename == "":
            return "No file selected"

        if audio.filename.lower().endswith(".wav"):
            filename = secure_filename(audio.filename)
            audio.save(os.path.join("static/", filename))

            result = process(f"static/{filename}".encode(), "static/output.wav".encode(), factor)

            return render_template("index.html", filename = filename)

    else:
        return render_template("index.html")
