# from turtle import Turtle, Screen
# timmy=Turtle()
# timmy.shape("turtle")
# timmy.color("plum")
# timmy.forward(100)
# timmy.right(90)
# timmy.forward(100)
# timmy.right(90)
# timmy.forward(100)
# timmy.right(90)
# timmy.forward(100)
# screen=Screen()
# screen.exitonclick()
import turtle as t
import random

tim =t.Turtle()
# for i in range(100):
#     tim.forward(10)
#     tim.penup()
#     tim.forward(10)
#     tim.pendown()
colors=["red","plum","black","gold","cyan","blue","purple","wheat"]
def draw_shape(sides):
    angle = 360 / sides
    for i in range(sides):
        tim.forward(100)
        tim.right(angle)
for shape_sides in range(3,15):
    tim.color(random.choice(colors))
    draw_shape(shape_sides)