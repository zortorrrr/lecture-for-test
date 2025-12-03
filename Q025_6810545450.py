# Name: Kasithat Panya
# Student ID: 6810545450

from pathlib import Path

# f = open("story.txt","w")
# f.write("A black cat sat on a black mat. The cat was sleepy.")
# f.close()

name = Path(input("Enter the input filename: "))
word = input("Enter the word to find: ")
replace = input("Enter the replacement word: ")
output = input("Enter the output filename: ")

if  name.exists():
    f = open(f"{name}" , "r" , encoding="utf-8")
    j = f.read().replace(word , replace)
    k = open(f"{output}" , "w" , encoding = "utf-8")
    k.write(j)
    print(f"\nReplacement complete. Content saved to {output}")
else:
    print(f"Error: Input file '{name.name}' not found.")
f.close()
k.close()
