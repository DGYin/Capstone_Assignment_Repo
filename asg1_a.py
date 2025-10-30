import turtle

turtle.speed(13)  # Painting speed control

def DrawFlower(brushsize: 3, radius, pedals):
    for p in range(pedals):
        # Brush
        color = hex(int(0xF0FBF0 / (p + 1) -1))
        turtle.color("#"+color[2:])
        turtle.pensize(5)
        # Pedal
        turtle.circle(radius,90)
        turtle.left(90)
        turtle.circle(radius,90)
        turtle.left(90)
        # Rotate 
        turtle.left(360/pedals)
    turtle.done()

DrawFlower(3, 150, 15)
