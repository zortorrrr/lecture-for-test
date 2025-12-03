# Name: Kasithat Panya
# Student ID: 6810545450

class CoffeeMachine:
    def __init__(self, water, beans):
        self.__water_level = int(water)
        self.__beans_level = int(beans)

    def __grind_beans(self):
        if self.__beans_level < 0:
            self.__beans_level = 0
        else:
            self.__beans_level -= 10
        return "Grinding coffee beans..."
    
    def __heat_water(self):
        if self.__water_level < 0 :
            self.__water_level = 0 
        else:
            self.__water_level -= 20
        return "Heating water..."
    
    def __pour_espresso(self):
        return "Pouring espresso shot..."
    
    def make_espresso(self):
        if self.__beans_level >= 10 and self.__water_level >= 20:
            print(self.__heat_water())
            print(self.__grind_beans())
            print(self.__pour_espresso())
            print("Your espresso is ready!")
        else:
            print("Error: Please refill water or beans.")

    def get_status(self):
        return f"Water: {self.__water_level}, Beans: {self.__beans_level}"
    


water = int(input("Enter initial water level: "))
bean = int(input("Enter initial beans level: "))
coffee = CoffeeMachine(water, bean)

while True:
    com = input("Enter command (make/status/exit): ").lower()
    if com == "exit":
        print("Goodbye.")
        break
    elif com == "make":
        coffee.make_espresso()
    elif com == "status":
        print(coffee.get_status())
    else:
        continue

