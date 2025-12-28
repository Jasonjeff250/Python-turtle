import turtle #drawing library
#setup the drawing screen
screen = turtle.Screen()#heigth and width of the screen
screen.setup(width=800, height=600)
#bg color
screen.bgcolor("lightgrey")
#setup the drawing pen
pen = turtle.Turtle()
pen.color("blue")
pen.pensize(3)
pen.speed(3)
#shape information
for i in range(4):
    pen.forward(90)
    pen.right(90)
    
#finish the drawing
turtle.done()