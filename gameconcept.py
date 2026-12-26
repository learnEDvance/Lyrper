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

song=["Tonight", "we", "rise", "above", "the", "crowd", 0,
    "No", "more", "hiding", "no", "more", "quiet", 0,
    "We", "will", "make", "the", "whole", "world", 0,
    "remember", "our", "names", 0,

    "Higher", "and", "higher", 0,
    "We're", "reaching", "for", "the", "stars", 0,
    "The", "future", "is", "ours", 0,
    "And", "nothing", "can", "stop", "us", 0,

    "Build", "the", "dream", 0,
    "Control", "the", "screen", 0,
    "Make", "them", "watch", 0,
    "Make", "them", "believe", 0,
    "We'll", "shine", "brighter", 0,
    "Than", "we", "ever", "have", "before", 0,

    "They", "will", "know", 0,
    "They", "will", "see", 0,
    "There", "is", "no", "one", 0,
    "Above", "me", 0
]

def keypress(takey):
    key=msvcrt.getch().decode()
    if key==takey:
        return True
    else:
        return False

def options(word):
    optli=[]
    while len(optli)<8:
        choice=random.choice(dictionary)
        if choice not in optli and choice!=word:
            optli.append(choice)
    optli.append(word)
    random.shuffle(optli)
    return(optli)

for i in range(len(song)):
    for l in range(i):
        if song[l]!=0:
            print(song[l],end=' ')
        else:
            print()
    if song[i]!=0:
        option=options(song[i])
        print('\nCHOOSE->')
        for j in range(9):
            print(f'{j+1}. '+option[j])
        selected=False
        while selected==False:
            selected=keypress(str(option.index(song[i])+1))
    else:
        continue
    print('\033[2J\033[H',end='')
print('\n================song=ended==========================')