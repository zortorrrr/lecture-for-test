# Name: Kasithat Panya
# Student ID: 6810545450

class Vehicle: 
    def __init__(self, brand, year):
        self.brand = brand
        self.year = int(year)
        self.speed = 0

    def accelerate(self, amount):
        if amount > 0:
            self.speed += amount
        return f"{self.brand} accelerates."
    
    def brake(self, amount):
        if amount > 0:
            self.speed = max(0, self.speed - amount)
        return f"{self.brand} brakes."

    def get_status(self):
        return f"{self.brand} Speed: {self.speed}"

class Car(Vehicle):
    def __init__(self, brand, year, num_doors):
        super().__init__(brand, year)
        self.num_doors = int(num_doors)

class Motorcycle(Vehicle):
    def __init__(self, brand, year, has_sidecar):
        super().__init__(brand, year)
        if isinstance(has_sidecar, str):
            self.has_sidecar = (has_sidecar.strip() == "True")
        else:
            self.has_sidecar = bool(has_sidecar)





vehicles = []

while True:
    reg = input("Register vehicle (car/motorcycle/done): ").lower()
    if reg == "done":
        break
    elif reg == "car":
        brand = input("Enter brand: ")
        year = int(input("Enter year: "))
        num_doors = int(input("Enter number of doors: "))
        vehicles.append(Car(brand, year, num_doors))
        print("Vehicle added.")
    elif reg == "motorcycle":
        brand = input("Enter brand: ")
        year = int(input("Enter year: "))
        has_sidecar = input("Has sidecar (True/False): ")
        vehicles.append(Motorcycle(brand, year, has_sidecar))
        print("Vehicle added.")
    else:
        continue

print("--- Registered Vehicles ---")
for v in vehicles:
    print(v.brand)
print("---------------------------")

while True:
    raw = input("Enter command: ").strip()
    if not raw:
        print("Invalid command.")
        continue

    parts = raw.split()
    keyword = parts[0].lower()

    if keyword == "exit":
        print("Goodbye.")
        break

    elif keyword == "status":
        for v in vehicles:
            print(f"Status: {v.get_status()}")

    elif keyword in ("accel", "brake"):
        if len(parts) != 3:
            print("Invalid command.")
            continue

        brand = parts[1]
        try:
            value = int(parts[2])
        except ValueError:
            print("Invalid command.")
            continue

        target = None
        for v in vehicles:
            if v.brand.lower() == brand.lower():
                target = v
                break

        if target is None:
            print("Vehicle not found.")
            continue

        if keyword == "accel":
            print(target.accelerate(value))
        else:
            print(target.brake(value))

        for v in vehicles:
            print(f"Status: {v.get_status()}")

    else:
        print("Invalid command.")
