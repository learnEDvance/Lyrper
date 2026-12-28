import math
import sys
import io

frame=io.StringIO()

def circle(r):
    for i in range(-r,r+1):
        for j in range(-r,(r+1)):
            if i**2+j**2<=r**2:
                print('..',end='')
            else:
                print('  ',end='')
        print()

print(' \033[row;colH',end='')