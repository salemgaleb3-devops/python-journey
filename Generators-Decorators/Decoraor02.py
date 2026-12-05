
def myDecorator(func):  # Decorator

    def natedfun(*numbrers): # any name it just for Decorator

        for num in numbrers:
            if num < 0 :

                print("one number is negative")

        func(*numbrers)  # function Execute

    return natedfun

@myDecorator
def myclaculation(n1, n2, n3):

    print(n1+n2+n3)


myclaculation(50,-30, 30)
