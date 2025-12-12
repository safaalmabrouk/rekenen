from turtle import *

bgpic("plattegrond-groningen.gif")
speed(10000)

def spot(color, title):
    fillcolor(color)
    begin_fill()
    for i in range(360):
        forward(0.2)
        right(1)
    write(title)
    end_fill()

penup()
goto(320, 265)
pendown()
spot("red", "A")

penup()
goto(-255, -285)
pendown()
spot("blue", "B")

penup()
goto(320, 265)
pendown()
pencolor("red")
width(5)

punten = [
    (315, 253),
    (354, 172),
    (246, 45),
    (180, -7),
    (121, -35),
    (64, -52),
    (-6, -89),
    (-194, -83),
    (-217, -167),
    (-257, -193),
    (-235, -240),
    (-257, -291)
]

for x, y in punten:
    goto(x, y)

input("")