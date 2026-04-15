#TO PROVE THAT EVERY 2N IS SUM OF TWO PRIME NUMBERS
def ispr(n):
        if n>1 :
                for j in range(2,n):
                        if n%j==0 :
                                return False
                else:
                        return True
def gpl(num):
        rl=[]
        for i in range(2,num+1):
             if ispr(i):
                     rl.append(i)
        return(list(rl))
def pp(num):
        l1=gpl(num)
        l2=gpl(num)
        for a in l1 :
                for b in l2:
                        if a+b==num:
                                return (a,b)
        return False
from turtle import *
from gp_tools import cordiax,gt
cc=(-600,-300)
ys=10
xs=10
cordiax(yscale=ys,xscale=xs,sc=cc,fs=6,grid='light blue',write=False)
t=gt(pen='up',x=cc[0],y=cc[1],pencolor='red',penwid=1)
z=(600-cc[0])//xs +1
for num in range(0,z,2):
        tu=sum(gpl(num))/20
        t.goto(cc[0] + xs*num ,cc[1]+ tu*ys)
        t.dot(5,'blue')
