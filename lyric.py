import time
import os
import json
import random
import pygame
pygame.mixer.init()

chosen=int(input('enter song:'))
pygame.mixer.music.load(f'song/{chosen}.mp3')
with open(f'lyrics/{chosen}.json','r') as file:
    data=json.load(file)
    lyr=data['lyr']
    pause=data['pause']
    title=data['title']
    artist=data['artist']
os.system('cls')
print(f'Song:{title}')
print(f'Artist:{artist}')
pygame.mixer.music.play()
for i in range(len(lyr)):
    time.sleep(pause[i])
    if lyr[i]==0:
        print()
    else:
        print(lyr[i],end='')
input()