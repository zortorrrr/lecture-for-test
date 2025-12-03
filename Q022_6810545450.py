# Name: Kasithat Panya
# Student ID: 6810545450

from pathlib import Path

# f = open("poem.txt", "w" )
# f.write("Roses are red,\nViolets are blue.")
# f.close()
# f = open("poem.txt","r")

name = Path(input("Enter the filename to read: "))

if name.exists():
    with open(name, 'r', encoding='utf-8') as f:
        print("--- File Content ---")
        contest = f.read()
        print(contest)
        print("")
        print("--- Word Count ---")
        word_count = len(contest.split())

        print(f"Total words: {word_count}")
else:
    print(f"Error: The file '{name}' was not found.")




