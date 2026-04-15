from turtle import*
from math import*
inf_line_list=[]
turtle_list=[]
s=Screen()
def slen():
        s=Screen()
        return s.window_width()
def swid():
        s=Screen()
        return s.window_height()
cd={'O':(0,0),'xs':20,'ys':20}
def update():
        global cd
        cd['ww']=slen()
        cd['wh']=swid()
def gt(pen='up',x=0,y=0,speed=0,pencolor='black',seen=False,penwid=1):
        t=Turtle(visible=False)
        t.speed(speed)
        t.penup()
        t.goto(x,y)
        t.pencolor(pencolor)
        t.pensize(penwid)
        if pen=='down':
                t.pendown()
        if seen :
                t.showturtle()
        return t

def cordiax(length=638,bredth=688,
            write=True,yscale=cd['ys'],
            xscale=cd['xs'],
            color='black',fs=7*(20//cd['xs']),
            sc=cd['O'],grid='light blue',
            grid_div=1,gwid=0.5,rd=cd,jump=(1,1),g_jump=False):
        #updates to cd
        global cd
        cd={'ww':slen(),'wh':swid(),'O':sc,'xs':xscale,'ys':yscale}
        xc=-sc[0]
        yc=-sc[1]
        l=length
        b=bredth
        #MAKING THE GRID
        if grid :
                if g_jump:
                        pxr=range(sc[0],l//2+1,(xscale//grid_div)*g_jump[0])
                        nxr=range(sc[0],-(l//2+1),-(xscale//grid_div)*g_jump[0])
                        pyr=range(sc[1],b//2+1,(yscale//grid_div)*g_jump[1])
                        nyr=range(sc[1],-(b//2+1),-(yscale//grid_div)*g_jump[1])
                else:
                        pxr=range(sc[0],l//2+1,(xscale//grid_div))
                        nxr=range(sc[0],-(l//2+1),-(xscale//grid_div))
                        pyr=range(sc[1],b//2+1,(yscale//grid_div))
                        nyr=range(sc[1],-(b//2+1),-(yscale//grid_div))
                xt=gt(pen='down',x=sc[0],y=sc[1],pencolor=grid,penwid=gwid)
                for x in pxr:
                        xt.goto(x,sc[1])
                        xt.pd()
                        xt.goto(x,b//2)
                        xt.goto(x,-b//2)
                        xt.pu()
                        xt.goto(x,sc[1])
                xt=gt(pen='down',x=sc[0],y=sc[1],pencolor=grid,penwid=gwid)
                for x in nxr:
                        xt.goto(x,sc[1])
                        xt.pd()
                        xt.goto(x,b//2)
                        xt.goto(x,-b//2)
                        xt.pu()
                        xt.goto(x,sc[1])
                xt=gt(pen='down',x=sc[0],y=-(b//2),pencolor=grid,penwid=gwid)
                for x in pyr:
                        xt.goto(sc[0],x)
                        xt.pd()
                        xt.goto(l//2,x)
                        xt.goto(-l//2,x)
                        xt.pu()
                        xt.goto(sc[0],x)
                xt=gt(pen='down',x=sc[0],y=-(b//2),pencolor=grid,penwid=gwid)
                for x in nyr:
                        xt.goto(sc[0],x)
                        xt.pd()
                        xt.goto(l//2,x)
                        xt.goto(-l//2,x)
                        xt.pu()
                        xt.goto(sc[0],x)
        #the axis
        pxr=range(sc[0],l//2+1,xscale*jump[0])
        nxr=range(sc[0],-(l//2+1),-xscale*jump[0])
        pyr=range(sc[1],b//2+1,yscale*jump[1])
        nyr=range(sc[1],-(b//2+1),-yscale*jump[1])
        xt=gt(pen='down',x=sc[0],y=sc[1],pencolor=color)
        for x in pxr:
                xt.goto(x,sc[1])
                xt.goto(x,sc[1]+1)
                xt.goto(x,sc[1]-1)
                xt.goto(x,sc[1])
                if (x+xc)!=0 and write  :
                        xt.write(str((x+xc)//xscale),align='center',font=('calibri',fs,'bold'))
        xt=gt(pen='down',x=sc[0],y=sc[1],pencolor=color)
        for x in nxr:
                xt.goto(x,sc[1])
                xt.goto(x,sc[1]+1)
                xt.goto(x,sc[1]-1)
                xt.goto(x,sc[1])
                if (x+xc)!=0 and write :
                        xt.write(str((x+xc)//xscale ),align='center',font=('calibri',fs,'bold'))
        xt=gt(pen='down',x=sc[0],y=sc[1],pencolor=color)
        for x in pyr:
                xt.goto(sc[0],x)
                xt.goto(sc[0]+1,x)
                xt.goto(sc[0]-1,x)
                xt.goto(sc[0],x)
                if x+yc!=0 and write :
                        xt.write('  '+str((x+yc)//yscale ),align='left',font=('calibri',fs,'bold'))
        xt=gt(pen='down',x=sc[0],y=sc[1],pencolor=color)
        for x in nyr:
                xt.goto(sc[0],x)
                xt.goto(sc[0]+1,x)
                xt.goto(sc[0]-1,x)
                xt.goto(sc[0],x)
                if write  :
                        xt.write('  '+str((x+yc)//yscale),align='left',font=('calibri',fs,'bold'))
def pp(x,y,color='red',width=5):
        tup=Turtle(visible=False)
        tup.pu()
        xh=cd['O'][0]+x*cd['xs']
        yh=cd['O'][1]+y*cd['ys']
        tup.goto(xh,yh)
        print(xh,yh)
        tup.dot(width,color)
'''def plot_funct(fx='x',xs=20,ys=20,scale=1,cc=(0,0),pd=False,pp=False,p='up',color='red',ps=1):
        sc=scale
        fx=fx.replace('x','(x)')
        nvx=(-600-cc[0])//xs +1
        pvx=(600-cc[0])//xs +1
        t=gt(pen=pu,x=cc[0],y=cc[1],pencolor=color,penwid=ps)
        for x in range(0,pvx*sc):
                num=pvx/sc
                tu=eval(fx.replace('x',str(num)))
                t.goto(cc[0] + xs*num ,cc[1]+ tu*ys)
                t.dot(5)
        t=gt(x=cc[0],y=cc[1],pencolor=color,penwid=ps)
        for x in range(0,nvx*sc,-1):
                num=x/sc
                tu=eval(fx.replace('x',str(num)))
                t.goto(cc[0] + xs*num ,cc[1]+ tu*ys)
                t.dot(5)'''
def give_xrange(x='sr'):
        if x=='sr':
                return(range(-(int(((slen()/2)+cd['O'][0])/cd['xs'])),int(((slen()/2)-cd['O'][0])//cd['xs'])+1))
        else:
                return(range(-(int(slen()/2)),int(slen()/2)+1))
def exists(a,M,m):
        if a<=M and a>=m :
                return True
        else:
                return False
def sx_rx(sx):
        return (sx*cd['xs']+ cd['O'][0])
def rx_sx(rx):
        return ((rx-cd['O'][0])/cd['xs'])
def sy_ry(sy):
        return (sy*cd['ys']+ cd['O'][1])
def ry_sy(ry):
        return ((ry-cd['O'][1])/cd['ys'])
def dp(x,fs=2):
        steps=swid()//fs
        toto1=Turtle(visible=False)
        toto1.speed(0)
        toto1.pu()
        toto1.goto(x,0)
        toto1.pd()
        for stp in range(steps//4):
                toto1.goto(x,toto1.ycor()+fs)
                toto1.pu()
                toto1.goto(x,toto1.ycor()+fs)
                toto1.pd()
        toto2=Turtle(visible=False)
        toto2.speed(0)
        toto2.pu()
        toto2.goto(x,0)
        toto2.pd()
        for stp in range(steps//4):
                toto2.goto(x,toto2.ycor()-fs)
                toto2.pu()
                toto2.goto(x,toto2.ycor()-fs)
                toto2.pd()
        global inf_line_list
        inf_line_list+=[toto1,toto2]

def fv(exp,x,dd=5):
        try:
                a=eval(exp)
                if a== tan(pi/2) or a==-tan(pi/2) or a==1.633123935319537e+16:
                        xa=0
                        make=1/xa
                elif type(a)==complex :
                        return False 
                else:
                        return a
        except ZeroDivisionError:
                dp(x,dd)
                return False
        except OverflowError:
                dp(x,dd)
                return False
        except ValueError :
                return False

def clear_canvas():
        global inf_line_list
        global turtle_list
        for i in inf_line_list :
                i.clear()
                del i
        for j in turtle_list :
                j.clear()
                del j
        inf_line_list=[]
        turtle_list=[]
#THERE ARE 2 WAYS TO PLOT A FUNCTN
#1.path plottor method
def path_plot(fx='x',color='blue',
              precision=1,w=1):
        p=precision
        fx=fx.replace('x','(x)')
        t=gt(pen='down',x=-slen()/2,y=cd['O'][1],pencolor=color)
        t.pensize(w)
        xr=give_xrange(x='rr')
        for px in range(-(int(slen()/2))*p,int(slen()/2)*p+1):
                rx=px/p
                sx=rx_sx(rx)
                sy=fv(fx.replace('x',str(sx)),rx)
                if sy or sy==0 :
                        if exists(sy_ry(sy),swid()/2,-swid()/2):
                                t.goto(rx,sy_ry(sy))
                                t.pd()
                        else:
                                t.pu()
                else:
                        t.pu()
        global turtle_list
        turtle_list.append(t)
        return(t)
#2.Point plotter method
def point_plot(fx='x',color='blue',
               precision=1,r=2):
        fx=fx.replace('x','(x)')
        t=gt(pen='up',x=-slen()/2,y=cd['O'][1])
        xr=give_xrange(x='rr')
        for ux in range(-precision*(int(slen()/2)),precision*int(slen()/2)+1):
                rx=ux/precision
                sx=rx_sx(rx)
                sy=fv(fx.replace('x',str(sx)),rx)
                if sy or sy==0 :
                        if exists(sy_ry(sy),swid()/2,-swid()/2):
                                t.goto(rx,sy_ry(sy))
                                t.dot(r,color)
        global turtle_list
        turtle_list.append(t)
        return(t)
def funcs():
        print('''List of executable functions
cordiax : to draw the coardinate system
update : update the system setting to match window size
cd : main base dictionary that stores graph dimentional data
path_plot : plot a continuous function
point_plot : plot a discontinuous function
''')
