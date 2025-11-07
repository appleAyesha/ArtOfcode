from myfunction import *

import turtle
from myfunction import draw_background, draw_fractal_forest

screen = turtle.Screen()
screen.setup(width=1000, height=800)
screen.title("Fractal Forest with Gradient Sky by Bob")
screen.tracer(0)
screen.colormode(1.0)


bob = turtle.Turtle()
bob.speed(0)
bob.hideturtle()


draw_background(bob, 1000, 800)
screen.update()


draw_fractal_forest(bob, trees=6, spacing=180)
screen.update()


