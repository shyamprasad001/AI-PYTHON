from turtle import *
import random
pensize(2)

colormode(255)
for i in range(1,20):
    for j in range(10):
        hideturtle()
        pencolor(random.randrange(0,255), random.randrange(0,255), random.randrange(0,255))
        speed(0)
        circle(75)
        left(5)
hideturtle() 
        
