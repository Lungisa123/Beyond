import csv
import os
from cs50 import SQL

# connection
db = SQL("sqlite:///books.db")

# move csv data to the db
def main():
    with open("books.csv", newline="") as f:
        reader = csv.DictReader(f)
    
    #add each author in the db
        for row in reader:

            # The combination of the UNIQUE condition and IGNORE ensures we only insert unique authors
            #db.execute("INSERT OR IGNORE INTO authors (full_name) VALUES (?)",row["author"].strip())

            # insert books in the db
            #Aproach#
            ## Get id of the author from the authors table then insert in the db as foreign key##
            aut_id = db.execute('SELECT id FROM authors WHERE full_name LIKE ?', '%'+ row["author"].strip() + '%' )
            aut_id = aut_id[0]["id"]
            db.execute("INSERT INTO books (isbn, year, title, author_id ) VALUES (?, ?, ?, ?)",
            row["isbn"], row["year"], row["title"], aut_id )

if __name__ == "__main__":
    main()
