from typing import Protocol


##         Generators    ######
## [1]  Generator is function with "yield" keyword instead of "return"
## [2]  It support iteration and return Generator iterator By calling "yield"
## [3]  Generator function can have one or more "yield"
## [4]  By using next() it resume from where it called "yield" not from beginning
## [5]  When called, It's not start automatically, It's only give you thr control.


def myGenerators() :

    yield 1
    yield 2
    yield 3

mygen = myGenerators()

# print(next(mygen))
# print ("Hello from python")
# print(next(mygen))
# print ("Hello from python")
# print(next(mygen))
print ("#" * 50 )

for number in mygen:

    print(number)
