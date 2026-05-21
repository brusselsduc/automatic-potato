import numpy as np

def IsPrime(x):
    if not type(x) == int:
        print('This number is not an integer!')
        return False
    if x < 2:
        print('This number is too small to be prime!')
        return False
    else:
        for i in range(2, int(np.ceil(np.sqrt(x)))):
            if x%i == 0:
                print('This number is not a prime')
                return False
            else:
                continue
        print('This number is a prime!')
        return True