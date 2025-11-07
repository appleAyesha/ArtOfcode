import turtle
bob = turtle.Turtle ()


def hexagon (size):
    for times in range(6):
        bob.forward (size)
        bob.left (60)


def tree (x,y) :
    jump (x,y)
    polygon (3,100,"green")
    bob.forward (40)
    bob.right (90)
    polygon(4,25,"brown")
    bob.left(90) 

def drawSquare(t, sz):
    for i in range(4):
        t.fd(sz)
        t.left(90)

def polygon (side, size, c) :
    bob.color ( c )
    angle = 360 / side
    bob.begin_fill ()
    for times in range (side) :
        bob.forward (size)
        bob,left (angle)
    bob.end_fill ()

def comet (size,angle,amt) :
    for times in range :
        bob.width (size)
        bob.forward (angle)
        bob.left (angle)

def jump (x,y) :
    bob.penup ()
    bob.goto (x,y)
    bob.pendown ()

def draw_eye ():
    bob.begin_fill ()
    bob.circle (120,90)
    bob.left (90)
    bob.circle (120,90)
    bob.left (90)
    bob.end_fill ()


import turtle
import random

def random_color():
    """Generate a random RGB color."""
    r = random.random()
    g = random.random()
    b = random.random()
    return (r, g, b)

def draw_gradient_sky(bob, width, height, start_color, end_color):
    """Draw a vertical gradient sky using thin horizontal stripes."""
    r1, g1, b1 = start_color
    r2, g2, b2 = end_color
    bob.penup()
    bob.goto(-width // 2, 0)
    bob.setheading(90)
    stripe_height = 2
    steps = height // stripe_height

    for i in range(steps):
      
        t = i / steps
        r = r1 + (r2 - r1) * t
        g = g1 + (g2 - g1) * t
        b = b1 + (b2 - b1) * t
        bob.color((r, g, b))

        
        bob.begin_fill()
        bob.setheading(0)
        bob.pendown()
        for _ in range(2):
            bob.forward(width)
            bob.left(90)
            bob.forward(stripe_height)
            bob.left(90)
        bob.end_fill()
        bob.penup()
        bob.forward(stripe_height)

    bob.setheading(0)

def draw_background(bob, screen_width, screen_height):
    """Draws a gradient sky, sun, and grass."""
    # Draw gradient sky (from deep blue to light blue)
    draw_gradient_sky(
        bob, 
        screen_width, 
        screen_height // 2, 
        start_color=(0.0, 0.2, 0.6),   
        end_color=(0.53, 0.81, 0.98)   
    )

    
    bob.penup()
    bob.goto(screen_width // 3, screen_height // 4)
    bob.pendown()
    bob.color("gold")
    bob.begin_fill()
    bob.circle(60)
    bob.end_fill()

    
    bob.penup()
    bob.goto(-screen_width // 2, 0)
    bob.setheading(0)
    bob.pendown()
    bob.color("#228B22")  
    bob.begin_fill()
    for _ in range(2):
        bob.forward(screen_width)
        bob.right(90)
        bob.forward(screen_height // 2)
        bob.right(90)
    bob.end_fill()

    bob.penup()
    bob.home()
    bob.pendown()

def draw_branch(bob, branch_length, thickness):
    """Draw one branch of the fractal tree using recursion."""
    if branch_length < 10:
        return

    bob.pensize(thickness)
    bob.color(random_color())

    bob.forward(branch_length)

    
    bob.right(25)
    draw_branch(bob, branch_length - random.randint(10, 20), thickness * 0.7)

    
    bob.left(50)
    draw_branch(bob, branch_length - random.randint(10, 20), thickness * 0.7)

    
    bob.right(25)
    bob.backward(branch_length)

def draw_fractal_forest(bob, trees, spacing):
    """Draw multiple fractal trees in a loop."""
    start_x = -spacing * (trees - 1) / 2
    for i in range(trees):
        bob.penup()
        bob.goto(start_x + i * spacing, -250)
        bob.setheading(90)
        bob.pendown()
        draw_branch(bob, random.randint(70, 110), 8)




    
       
    
