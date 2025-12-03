# Name: Kasithat Panya
# Student ID: 6810545450

while True:
    entry = input("Enter journal entry (or 'DONE' to exit): ")

    if entry == "DONE":
        print("Journal closed.")
        break

    with open("journal.log", "a", encoding="utf-8") as f:
        f.write(entry + "\n")

    print("Entry saved.")

