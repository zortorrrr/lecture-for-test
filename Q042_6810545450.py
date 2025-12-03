# Name: Kasithat Panya
# Student ID: 6810545450

class Motorcycle:
    def __init__(self):
        self.speed = 0
        self.mileage = 0
    
    def start(self):
        return "Motorcycle is starting..."
    
    def accelerate(self, amount):
        self.speed += amount
        return (f"Accelerating... Current speed: {self.speed:.0f} km/h")
    
    def add_mileage(self, distance):
        self.mileage += distance 
        return None
    
    def stop(self):
        self.speed = 0
        return ("Motorcycle has stopped.")
    
    def get_status(self):
        return f"Current Speed: {self.speed} km/h, Total \
Mileage: {self.mileage} km"
    

bike = Motorcycle()


while True:
    com = input("Enter command: ").split()
    com1 = com[0].lower()

    if com1 == "exit":
        print("Goodbye.")
        break

    elif com1 == "start":
        print(bike.start())

    elif com1 == "accel":
        if len(com) < 2:
            print("Invalid command. Please try again.")
            continue

        try:
            val = float(com[1])
        except ValueError:
            print("Invalid command. Please try again.")
            continue
        if val <= 0:
            print("Invalid command. Please try again.")
            continue
        print(bike.accelerate(val))

    elif com1 == "mileage":
        if len(com) < 2:
            print("Invalid command. Please try again.")
            continue
        try:
            distant = float(com[1])
        except ValueError:
            print("Invalid command. Please try again.")
            continue
        if distant <= 0:
            print("Invalid command. Please try again.")
            continue

        bike.add_mileage(distant)
    
    elif com1 == 'stop':
        print(bike.stop())

    elif com1 == "status":
        print(bike.get_status())

    else:
        print("Invalid command. Please try again.")
    


    
