import turtle

screen = turtle.Screen()
screen.bgcolor("white")

# Create a turtle
t = turtle.Turtle()
t.pencolor("green yellow")
t.pensize(3)
t.speed(13)

for _ in range(8):
    for _ in range(8):
        t.forward(100)
        t.left(45)
    t.left(45)

turtle.done()