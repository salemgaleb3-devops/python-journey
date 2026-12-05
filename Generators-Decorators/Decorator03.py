
from time import time

def speedTest(func):
    def wrapper() :

        stert =time()

        func()

        end = time()

        print(f"function runing time is {end-stert}")

    return wrapper

@speedTest
def bigloop():

    for i in range(0, 200000):

        print(i)

bigloop()

        

