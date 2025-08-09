import turtle

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Turtle Pattern Project")

# Create the turtle
pen = turtle.Turtle()
pen.speed(0)  # Fastest drawing speed
pen.color("cyan")

# Draw a colorful star pattern
colors = ["red", "orange", "yellow", "green", "blue", "purple"]

for i in range(60):
    pen.color(colors[i % len(colors)])  # Change color every step
    pen.forward(100)
    pen.right(144)  # Star angle
    pen.forward(100)
    pen.left(72)
    pen.right(6)    # Rotate for the next star

# Hide the turtle and finish
pen.hideturtle()

turtle.done()