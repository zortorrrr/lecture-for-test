# Name: Kasithat Panya
# Student ID: 6810545450

class Vehicle: 
    def __init__(self, brand, year):
        self.brand = brand
        self.year = int(year)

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



reg = input("Register (car/motorcycle): ").lower()
if reg == "car":
    brand = input("Enter brand: ")
    year = int(input("Enter year: "))
    num_doors = int(input("Enter number of doors: "))
    c = Car(brand, year, num_doors)
    print(f"Registered: Brand: {c.brand}, Year: {c.year}, Doors: {c.num_doors}")
elif reg == "motorcycle":
    brand = input("Enter brand: ")
    year = int(input("Enter year: "))
    has_sidecar = input("Has sidecar (True/False): ")
    ca = Motorcycle(brand, year, has_sidecar)
    print(f"Registered: Brand: {brand}, Year: {year}, Sidecar: {has_sidecar}")
else:
   pass
