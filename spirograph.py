import turtle as t
import random
tim=t.Turtle()
t.colormode(255)
def random_color():
    r=random.randint(0,255)
    g=random.randint(0,255)
    b=random.randint(0,255)
    random_color=(r,g,b)
    return random_color
tim.speed("fastest")
def spiro(gap_size):

    for i in range(int(360/gap_size)):
        tim.color(random_color())
        tim.setheading(tim.heading()+ 10)
        tim.circle(100)
spiro(5)
screen=t.Screen()
screen.exitonclick()
