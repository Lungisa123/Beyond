from flask import Flask, render_template, request, session
from flask_session import Session
from werkzeug.utils import secure_filename
from tempfile import mkdtemp
import os, ctypes
# make use of sessions  to ensure data is not lost

app = Flask(__name__)

app.config["SESSION_FILE_DIR"] = mkdtemp()
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)


# import the C function
volume = ctypes.CDLL("./volume.so")
process = volume.volume_factor

# function input types
process.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.c_float]

# function return type
process.restype = ctypes.c_int

# global variables
up = "upload_file"
af = "audio_factor"

@app.route("/", methods = ["POST", "GET"])
def index():

    if request.method == "POST":

        step = request.form.get("step")

        if not step:
            return "Not found Lol",404


        match step:

            case value if value == up:
                if "audio" not in request.files:
                    return "No file selected"
        
                audio = request.files["audio"]

                if audio.filename == "":
                    return "No file selected"

                if audio.filename.lower().endswith(".wav"):

                    # get name of the file
                    filename = secure_filename(audio.filename)
                    session["file_name"] = filename
                    # save file in static folder
                    audio.save(os.path.join("static/", filename))


                    return render_template("index.html", filename = session["file_name"], af = af, up = up)
                else:
                    return "wav files only"

            case value if value == af:
                factor = request.form.get("factor", type = float)

                if factor and factor > 0:
        
                    result = process(f"static/{session["file_name"]}".encode(), "static/output.wav".encode(), factor)

                    return render_template("index.html", filename = session["file_name"], output = "output.wav", af = af, up = up)


            case _:
                return "Not found",404

    else:
        return render_template("index.html", af = af, up = up)


@app.route("/factor", methods = ["POST"])
def factor():
    
    if filename is None:
        return yhoo

    if request.method == "POST":
        factor = request.form.get("factor", type = float)

        if factor and factor > 0:
        
            result = process(f"static/{filename}".encode(), "static/output.wav".encode(), factor)

            return render_template("output.html", filename = filename)
