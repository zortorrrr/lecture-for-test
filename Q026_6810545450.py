# Name: Kasithat Panya
# Student ID: 6810545450

import csv

print("--- Enter Contact 1 ---")
rows = [] 
count = 1

while True:
    name = input("Name: ")
    email = input("Email: ")
    phone = input("Phone: ")
    rows.append([name, email, phone])
    
    choice = input("Add another contact? (yes/no): ").lower()
    if choice == "no":
        print()
        break
    else:
        print()
        count += 1
        print(f"--- Enter Contact {count} ---")
        continue
        

with open("contacts.csv", "w", newline="", encoding="utf-8") as f:
    write = csv.writer(f)
    write.writerow(["Name", "Email", "Phone"])
    write.writerows(rows)

print("Contact list saved to contacts.csv.")
