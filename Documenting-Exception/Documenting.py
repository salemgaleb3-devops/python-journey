
####    Documenting    ######

###  Docs string and Commiting VS Documenting
# [1] Documenting string for Class, Modules, and Function
# [2] Can be accessed from the help or doc attribute
# [3] Made for understand the functionality of complex code
# [4] there is one line and multiple line Docs string

# def bamakhram(name) :
#
#     ''' This is function to say hello from bamakhram '''
#     print(f" hello {name} from bamakhram")
#
# # bamakhram("salem")
#
# # print (bamakhram.__doc__)
# help(bamakhram)

def bamakhram(name) :
    """
    this function is to say hello from bamakhram
        that help you
    for say hello the any
        person

    """

    print(f" hello {name} from bamakhram")

print(bamakhram.__doc__)
