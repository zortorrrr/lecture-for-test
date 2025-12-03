import turtle
import random

class Polygon:

    def __init__(self, num_sides=3, haveinside = False):
        self.num_sides = num_sides
        self.haveinside = haveinside
        self.size = random.randint(50, 150)
        self.orientation = random.randint(0, 90)
        self.location = [random.randint(-300, 300), random.randint(-200, 200)]
        self.color = self.get_new_color()
        self.border_size = random.randint(1, 10)
        
       
    def get_new_color(self):
        return (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))


    def draw_polygon(self):
        turtle.penup()
        turtle.goto(self.location[0], self.location[1])
        turtle.setheading(self.orientation)
        turtle.color(self.color)
        turtle.pensize(self.border_size)
        turtle.pendown()
        for _ in range(self.num_sides):
            turtle.forward(self.size)
            turtle.left(360/self.num_sides)
        turtle.penup()

    def draw(self):
        self.draw_polygon()
        if self.haveinside:
            for i in range(2):
                self.reduction_ratio = 0.618
                turtle.penup()
                turtle.forward(self.size*(1-self.reduction_ratio)/2)
                turtle.left(90)
                turtle.forward(self.size*(1-self.reduction_ratio)/2)
                turtle.right(90)
                self.location[0] = turtle.pos()[0]
                self.location[1] = turtle.pos()[1]

                self.size *= self.reduction_ratio
                self.draw_polygon()




num =int(input("Which art do you want to generate? Enter a number between 1 to 9 inclusive: "))
turtle.speed(0)
turtle.bgcolor('black')
turtle.tracer(0)
turtle.colormode(255)


try:
    num = int(num)
    if num == 1:
        for i in range(30):
            run = Polygon(3)
            run.draw()

    elif num == 2:
        for i in range(30):
            run = Polygon(4)
            run.draw_polygon()

    elif num == 3:
        for i in range(30):
            run = Polygon(5)
            run.draw_polygon()

    elif num == 4:
        for i in range(30):
            run = Polygon(random.randint(3,5))
            run.draw()

    elif num == 5:
        for i in range(30):
            run = Polygon(3,True)
            run.draw()

    elif num == 6:
        for i in range(30):
            run = Polygon(4,True)
            run.draw()
    
    elif num == 7:
        for i in range(30):
            run = Polygon(5,True)
            run.draw()

    elif num == 8:
        for i in range(30):
            run = Polygon(random.randint(3,5),True)
            run.draw()
    
    elif num == 9:
        for i in range(30):
            run = Polygon(random.randint(3,5),random.choice((True,False)))
            run.draw()
    else:
        raise ValueError
except:
    print("try again")


turtle.done()

