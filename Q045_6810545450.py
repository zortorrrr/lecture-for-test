# Name: Kasithat Panya
# Student ID: 6810545450

class Dog:
    def speak(self):
        return "Woof!"

class Cat:
    def speak(self):
        return "Meow!"

class Robot:
    def speak(self):
        return "Beep Boop!"
    
while True:

    kind = input("Create (dog/cat/robot/exit): ").lower()
    if kind == "exit":
        print("Goodbye.")
        break
    elif kind == "dog":
        print(Dog().speak())
    elif kind == "cat":
        print(Cat().speak())
    elif kind == "robot":
        print(Robot().speak())
    else:
        print("Invalid choice. Please try again.")