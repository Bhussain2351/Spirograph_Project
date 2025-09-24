from turtle import Turtle, Screen,colormode,circle
from random import randint,choice


timmy =Turtle()
timmy.hideturtle()
timmy.speed("fastest")

direction=[0,90,180,270]


colormode(255)

def color():
    r=randint(0,255)
    g=randint(0,255)
    b=randint(0,255)
    random_color=(r,g,b)
    return random_color

def draw_spirograph(size_of_the_gap):
    for _ in range(int(360/size_of_the_gap)):
        timmy.color(color())
        timmy.circle(100)
        timmy.setheading(timmy.heading()+size_of_the_gap)

draw_spirograph(3)














screen = Screen()
screen.exitonclick()



