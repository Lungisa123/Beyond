import csv
import os

# move csv data to the db
def main():
    f = open("books.csv")
    reader = csv.reader(f)
    
    #add each author in the db
    for author in reader:

if __name__ == "__main__":
    main()
