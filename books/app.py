from database import db
from flask import Flask, render_template, redirect, request

app = Flask(__name__)


@app.route("/", methods = ["POST", "GET"])
def index():

    if request.method == "POST":
        query = request.form.get("query")

        results = db.execute("""SELECT * FROM books 
                            INNER JOIN authors 
                            ON authors.id = books.author_id
                            WHERE books.title LIKE ? 
                            OR authors.full_name LIKE ?""",
                            '%' + query + '%', '%' + query + '%' )
        
        if results:
            return render_template("index.html", results = results)
        else:
            return render_template("index.html", message = "No results Found")


    else:
        return render_template("index.html")
