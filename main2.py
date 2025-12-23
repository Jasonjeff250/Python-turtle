import turtle
#setup the screen
screen=turtle.Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
#setup the pen
pen=turtle.Turtle()
pen.speed(5)
pen.pensize(5)
#pencolors
colors=["red","green","blue","yellow","purple","orange"]
#draw a colorful spiral
distance=10
for i in range(100):
    pen.color(colors[i % len(colors)])
    pen.forward(distance)
    pen.right(30)
    distance += 2
#finish the drawing
turtle.done()
