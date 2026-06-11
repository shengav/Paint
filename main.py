from turtle import *
t=Turtle()
t.shape('circle')
t.color('blue')
t.speed(100)
t.pendown()
def draw(x,y):
    t.goto(x,y)
t.ondrag(draw)
def move(x,y):
    t.penup()
    t.goto(x,y)
    t.pendown()

def stepUp():
    t.goto(t.xcor(),t.ycor()+1)
def stepDown():
    t.goto(t.xcor(),t.ycor()-1)
def stepRight():
    t.goto(t.xcor()+1,t.ycor())
def stepLeft():
    t.goto(t.xcor()-1,t.ycor())

def color_red():
    t.color('red')
def color_gren():
    t.color('green')
def color_blue():
    t.color('blue')
def color_white():
    t.color('white')
def color_yellow():
    t.color('yellow')
def color_black():
    t.color('black')
def color_gray():
    t.color('gray')
def color_violet():
    t.color('violet')
def color_snow():
    t.color('snow')
def color_lavender():
    t.color('lavender')
def color_palegreen():
    t.color('palegreen')
def color_aquamarine():
    t.color('aquamarine')
def color_paleturquoise():
    t.color('paleturquoise')
def color_pink():
    t.color('pink')
def color_silver():
    t.color('silver')
def color_tomato():
    t.color('tomato')
def color_greenyellow():
    t.color('greenyellow')
def color_tan():
    t.color('tan')
def color_skyblue():
    t.color('skyblue')
def color_plum():
    t.color('plum')
def color_hotpink():
    t.color('hotpink')
def color_orange():
    t.color('orange')
def color_gold():
    t.color('gold')
def color_lawngreen():
    t.color('lawngreen')
def color_mediumslateblue():
    t.color('mediumslateblue')
def color_orchid():
    t.color('orchid')
def color_palevioletred():
    t.color('paleoletred')
def color_chocolate():
    t.color('chocolate')
def color_lime():
    t.color('lime')
def color_mediumspringgreen():
    t.color('mediumspringgreen')
def color_cayn():
    t.color('cyan')
def color_royallblue():
    t.color('royallblue')
def color_slateblue():
    t.color('slateblue')
def color_brown():
    t.color('brown')
def color_lightseagreen():
    t.color('lightseagreen')
def color_deepskyblue():
    t.color('deepskyblue')
def color_fuchsia():
    t.color('fuchsia')
def color_magenta():
    t.color('magenta')
def color_olive():
    t.color('olive')
def color_navy():
    t.color('navy')
def color_indigo():
    t.color('indigo')
def color_purple():
    t.color('purple')
def color_forestgreen():
    t.color('forestgreen')
def color_teal():
    t.color('teal')

def color_():
    c=int(input('Напишите цвет на английском языке:'))
    t.color(c)
def triangle():
    z=int(input('Сторона треугольника:'))
    for i in range(3):
        t.forward(z)
        t.left(120)
def square():
    x=int(input('Сторона квадрата:'))
    for i in range(4):
        t.forward(x)
        t.left(90)
def circle():
    v=int(input('Радиус окружности:'))
    t.circle(v)

def begin_fil():
    t.begin_fill()
def end_fil():
    t.end_fill()

def pinsize1():
    t.pensize(1)
def pinsize2():
    t.pensize(2)
def pinsize3():
    t.pensize(3)
def pinsize4():
    t.pensize(4)
def pinsize5():
    t.pensize(5)
def pinsize6():
    t.pensize(6)
def pinsize7():
    t.pensize(7)
def pinsize8():
    t.pensize(8)
def pinsize9():
    t.pensize(9)

def shape_turtle():
    t.shape('turtle')
def shape_circle():
    t.shape('circle')
def shape_triangle():
    t.shape('triangle')
def shape_square():
    t.shape('square')
def shape_arrow():
    t.shape('arrow')

scr=t.getscreen()

scr.onscreenclick(move)

scr.listen()

scr.onkey(stepDown,'Down')
scr.onkey(stepUp,'Up')
scr.onkey(stepRight,'Right')
scr.onkey(stepLeft,'Left')

scr.onkey(color_red,'r')
scr.onkey(color_gren,'g')
scr.onkey(color_blue,'b')
scr.onkey(color_yellow,'q')
scr.onkey(color_white,'Backspace')
scr.onkey(color_black,'w')
scr.onkey(color_gray,'e')
scr.onkey(color_violet,'t')
scr.onkey(color_snow,'Delete')
scr.onkey(color_pink,'y')
scr.onkey(color_silver,'u')
scr.onkey(color_tomato,'i')
scr.onkey(color_greenyellow,'o')
scr.onkey(color_tan,'p')
scr.onkey(color_skyblue,'d')
scr.onkey(color_plum,'f')
scr.onkey(color_orange,'h')
scr.onkey(color_gold,'j')
scr.onkey(color_chocolate,'k')
scr.onkey(color_lime,'l')
scr.onkey(color_cayn,'z')
scr.onkey(color_brown,'x')
scr.onkey(color_magenta,'c')
scr.onkey(color_olive,'v')
scr.onkey(color_navy,'n')
scr.onkey(color_indigo,'m')
scr.onkey(color_purple,'Enter')

scr.onkey(begin_fil,'a')
scr.onkey(end_fil,'s')

scr.onkey(pinsize1,'1')
scr.onkey(pinsize2,'2')
scr.onkey(pinsize3,'3')
scr.onkey(pinsize4,'4')
scr.onkey(pinsize5,'5')
scr.onkey(pinsize6,'6')
scr.onkey(pinsize7,'7')
scr.onkey(pinsize8,'8')
scr.onkey(pinsize9,'9')

scr.onkey(shape_turtle,'Esc')
scr.onkey(shape_triangle,'Tab')
scr.onkey(shape_square,'Shift')
scr.onkey(shape_circle,'Ctrl')
scr.onkey(shape_arrow,'Insert')
