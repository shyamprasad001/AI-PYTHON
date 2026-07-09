from turtle import *
from random import *
colors = ['red', 'orange', 'yellow', 'blue', 'green', 'purple']
pensize(3)
bgcolor("black")
for i in  range (300):
    pencolor(choice(colors))
    forward(i)
    left(91)
hideturtle()
