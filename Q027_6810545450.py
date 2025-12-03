# Name: Kasithat Panya
# Student ID: 6810545450

# Name: Kasithat Panya
# Student ID: 6810545450

import csv

# with open("inventory.csv", "w", newline="", encoding="utf-8") as f:
#     write = csv.writer(f)
#     write.writerow(["ItemID", "ItemName", "Category", "Stock"])
#     write.writerow(["101", "Laptop", "Electronics", "15"])
#     write.writerow(["102", "Keyboard", "Electronics", "50"])
#     write.writerow(["201", "Apple", "Groceries", "200"])
#     write.writerow(["202", "Milk", "Groceries", "80"])
#     write.writerow(["301", "Desk", "Furniture", "10"])

category = input("Enter category to filter by: ").strip()
category1 = category.lower()


with open("inventory.csv", "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    next(reader)

    item = []

    for row in reader:
        itemid = row[1]
        item_cat = row[2] 
        stock = row[3]

        if item_cat.lower() == category1:
            item.append((itemid, stock))
    if item:
        print(f"Items in category '{category}': ")
        for itemid, stock in item:
            print(f"Item: {itemid}, Stock: {stock}")
    else:
        print(f"No items found in category '{category.title()}'.")

    f.close()
