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
            #print(row["author"].strip())
            # The combination of the UNIQUE condition and IGNORE ensures we only insert unique authors
            db.execute("INSERT OR IGNORE INTO authors (full_name) VALUES (?)",row["author"].strip())
            # insert authors

if __name__ == "__main__":
    main()
