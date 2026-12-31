import time
import os
import json
import random
import pygame
import colorama
import sys
from colorama import just_fix_windows_console   
just_fix_windows_console()
pygame.mixer.init()
resetgb=('\033[0m')
chosen=int(input('enter song:'))
pygame.mixer.music.load(f'song/{chosen}.mp3')
with open(f'lyrics/{chosen}.json','r') as file:
    data=json.load(file)
    lyr=data['lyr']
    pause=data['pause']
    title=data['title']
    artist=data['artist']
os.system('cls')

def gradient(current,last):
    stops=[(0.00,(0,0,0)),(0.25,(130,10,0)),(0.45,(255,40,0)),(0.65,(255,130,0)),(0.85,(255,220,0)),(1.00,(255,255,180))]
    t=max(0,min(1,current/max(1,last)))
    for i in range(len(stops)-1):
        p1,c1=stops[i]
        p2,c2=stops[i+1]
        if p1<=t<=p2:
            f=(t-p1)/(p2-p1)
            r=round(c1[0]+(c2[0]-c1[0])*f)
            g=round(c1[1]+(c2[1]-c1[1])*f)
            b=round(c1[2]+(c2[2]-c1[2])*f)
            return f'\033[38;2;{r};{g};{b}m'

def burn(lyric,item):
    sys.stdout.write('\033[H')
    for i in range(item):
        if lyric[i]==0:
            sys.stdout.write('\n')
        else:
            sys.stdout.write(gradient(i,item))
            sys.stdout.write(lyric[i])
    sys.stdout.write(resetgb)
    sys.stdout.flush()


print(f'Song:{title}')
print(f'Artist:{artist}')
time.sleep(1)
os.system('cls')
pygame.mixer.music.play()
for i in range(len(lyr)):
    time.sleep(pause[i])
    if lyr[i]==0:
        print()
    else:
        sys.stdout.write(resetgb)
        burn(lyr,i+1)
input()