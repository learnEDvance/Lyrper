import os
import random
import sys
import msvcrt
import nltk
nltk.download('words')
from nltk.corpus import words
import colorama
colorama.just_fix_windows_console()
dictionary=words.words()

song=['Namaste! ',0,'I ','am ','Edvance.']

def keypress(takey):
    key=msvcrt.getch().decode()
    if key==takey:
        return True
    else:
        return False

def options(word):
    optli=[]
    while len(optli)<3:
        choice=random.choice(dictionary)
        if choice not in optli and choice!=word:
            optli.append(choice)
    optli.append(word)
    random.shuffle(optli)
    return(optli)

for i in range(len(song)):
    print('\033[2J\033[H',end='')
    for l in range(i):
        if song[l]!=0:
            print(song[l],end=' ')
        else:
            print()
    if song[i]!=0:
        option=options(song[i])
        print('\nCHOOSE->')
        for j in range(4):
            print(f'{j+1}. '+option[j])
        selected=False
        while selected==False:
            selected=keypress(str(option.index(song[i])+1))
    else:
        continue
print('\n================song=ended==========================')