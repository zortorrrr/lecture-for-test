# Name: Kasithat Panya
# Student ID: 6810545450
import csv

with open("sales.tsv", "w", encoding="utf-8", newline="") as f:
    f.write("Region\tProduct\tSalesAmount\n")
    f.write("North\tLaptop\t1200.50\n")
    f.write("South\tMouse\t250.00\n")
    f.write("North\tKeyboard\t450.75\n")
    f.write("West\tLaptop\t1500.00\n")
    f.write("South\tKeyboard\t300.25\n")
    f.write("North\tMouse\t150.00\n")

total = {}

with open("sales.tsv", "r", encoding="utf-8") as f:
    reader = csv.reader(f, delimiter="\t")

    first = True
    for row in reader:
        if not row or all(cel == "" for cel in row):
            continue
        if first and row[0].lower() == "region":
            first = False
            continue
        first = False

        region = row[0].strip()
        sales_amount = float(row[-1].strip())

        if region not in total:
            total[region] = 0.0
        total[region] += sales_amount

print("--- Regional Sales Summary ---")
for region, amount in total.items():
    print(f"{region}: ${amount:.2f}")
