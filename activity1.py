import turtle
turtle.Screen().bgcolor("blue")
turtle.Screen().setup(300,400)
polygon = turtle.Turtle()

numsides = int(input("How many sides do you want:"))
sidelength = int(input("How long do you want the sides to be:"))

angle = 360 / numsides

for i in range(numsides):
    polygon.forward(sidelength)
    polygon.right(angle)