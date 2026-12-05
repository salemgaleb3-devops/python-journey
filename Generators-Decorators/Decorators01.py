#####         Decorators          ####
## [1]  Sometimes called meta programming
## [2]  every thing in python is object even function
## [3]  Decorator take function and add som functionality and return it
## [4]  Decorator warp other function and enhance their behaviour
## [5]  Decorator is higher Order function (Function accept other function as parameter)

def myDecorator(func):  # Decorator

    def natedfun(): # any name it just for Decorator

        print ("Befor")  # massage from Decorator

        func()  # function Execute

        print ("After")
    return natedfun

@myDecorator     ### لكي نطبق اي دالة يجب وضع قبل
def sayhello():

    print ("Hello from myDecorator")

sayhello()


