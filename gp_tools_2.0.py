#from tkinter import
from turtle import * 
s=Screen()
#s.bgcolor('black')
s.setup(1265,680)
tk_w=s.getcanvas().winfo_toplevel()
tk_w.geometry(f"+0+0")

t=Turtle()
t.speed(0)
t.pu()
def zipi(x,y):
        t.goto(x,y)
        print('(',x,',',y,')')
t.ondrag(zipi)
