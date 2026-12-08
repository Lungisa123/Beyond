import csv
import os
#from CS50 import SQL

# connection
#db = SQL("sqlite://books.db")

# move csv data to the db
def main():
    with open("books.csv", newline="") as f:
        reader = csv.DictReader(f)
    
    #add each author in the db
        for row in reader:
            print(row["year"])

if __name__ == "__main__":
    main()
