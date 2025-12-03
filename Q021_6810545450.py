# Name: Kasithat Panya
# Student ID: 6810545450

name = input("Enter your name: ")

with open("greeting.txt", "w") as f:
    f.write(f"Hello, {name}! Welcome to file handling.")

print("Greeting saved to greeting.txt")
