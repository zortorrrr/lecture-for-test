# Name: Kasithat Panya
# Student ID: 6810545450

# f = open("scores.txt", "w")
# f.write("Alice,88\nBob,92\nCharlie,78\nDavid,95\nEve,85")
# f.close()

f = open("scores.txt" , "r" , encoding = "utf-8")
j = f.read()
j = j.splitlines()

scorelst = []

for score0 in j:
    score1 = score0.split(",")
    scorelst.append(score1)

highest_name = ""
highest_score = "0"

for name, s in scorelst:
    score = s
    if score > highest_score:
        highest_score = score
        highest_name = name

total = 0
average = 0 

for j in scorelst:
    total += float(j[1])

average = total / len(scorelst)

print("--- Score Analysis ---")
print(f"Class Average: {average:.2f}")
print(f"Highest Score: {highest_name} with {highest_score} points.")
