import math
import sys
import io
import time

def circle(r):
    x=[]
    y=[]
    for a in range(-r,r+1):
        for b in range(-r,r+1):
            if a**2+b**2<=r**2:
                x.append(b)
                y.append(a)
    return x,y

def rotate(xmap,ymap,angle):
    x=xmap.copy()
    y=ymap.copy()
    for a in range(len(xmap)):
        x[a]=round((xmap[a]*math.cos(angle)-ymap[a]*math.sin(angle)))
        y[a]=round((xmap[a]*math.sin(angle)+ymap[a]*math.cos(angle)))
    return x,y

def absol(li):
    if min(li)>=0:
        return li
    lis=li.copy()
    flo=abs(min(li))
    for i in range(len(li)):
        lis[i]=li[i]+flo
    return lis

r=15
x,y=circle(r)
theta=0
phi=0