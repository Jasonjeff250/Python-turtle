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
sides=int(input("Enter the number of sides:"))
length=int(input("Enter the length of each side:"))
#calculate the angle
angle=360/sides
#draw the polygon
for i in range(sides):
    pen.forward(length)
    pen.left(angle)
#finish the drawing
turtle.done()