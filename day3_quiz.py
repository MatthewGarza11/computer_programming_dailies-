



#allows us to draw using vs code
import turtle
from turtle import *
 
pen = turtle.Turtle()
 
pen.pensize(2)
 
screen = turtle.Screen()
screen.bgcolor("lightblue")
screen.setup(width=640, height=640)
 
side_length = 32
 


# determines how fast the drawing is made 
pen.speed(0)
def pixel(x_pos,y_pos,colors):
    pen.penup()
    pen.goto(x_pos,y_pos)
    pen.pendown()
    pen.fillcolor(colors)
    pen.begin_fill()
    for _ in range(4):
        pen.forward(side_length)
        pen.right(90)            
    pen.end_fill()
#Drawing the outline of picachu
pixel(-160,320,"black")
pixel(-128,320,"black")
pixel(-128,288,"black")
pixel(-128,256,"black")
pixel(-128,224,"black")
pixel(-128,192,"black")
pixel(-96,160,"black")
pixel(-64,160,"black")
pixel(-32,192,"black")
pixel(0,192,"black")
pixel(32,224,"black")
pixel(64,224,"black")
pixel(96,224,"black")
pixel(96,192,"black")
pixel(64,160,"black")
pixel(64,128,"black")
pixel(32,128,"black")
pixel(32,96,"black")
pixel(32,64,"black")
pixel(64,32,"black")
pixel(64,0,"black")
pixel(96,-32,"black")
pixel(96,-64,"black")
pixel(96,-96,"black")
pixel(96,-128,"grey")
pixel(96,-160,"grey")
pixel(128,-60,"black")
pixel(160,-28,"black")
pixel(182,6,"black")
pixel()






pixel(64,-192,"grey")
pixel(64,-224,"grey")
pixel(64,-256,"grey")
pixel(32,-288,"grey")
pixel(0,-288,"grey")
pixel(-32,-288,"grey")
pixel(-64,-256,"grey")
pixel(-32,-224,"grey")
pixel(-64,-224,"grey")
pixel(-96,-224,"grey")
pixel(-128,-192,"grey")
pixel(-160,-192,"grey")
pixel(-192,-192,"grey")
pixel(-224,-192,"grey")
pixel(-256,-192,"grey")
pixel(-192,-160,"grey")
pixel(-224,-128,"grey")
pixel(-256,-160,"grey")
pixel(-224,-96,"black")
pixel(-256,-96,"black")
pixel(-288,-64,"black")
pixel(-256,-32,"black")
pixel(-288,0,"black")
pixel(-320,32,"black")
pixel(-320,64,"black")
pixel(-320,96,"black")
pixel(-288,128,"black")
pixel(-256,160,"black")
pixel(-224,192,"black")
pixel(-224,224,"black")
pixel(-192,256,"black")
pixel(-192,288,"black")

turtle.done()      
 
for y in range(3):
    for x in range(3):
        print(f"y: {y}, x: {x}")