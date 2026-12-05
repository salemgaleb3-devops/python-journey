
####    Date and Time   =>  Introduction  ############


import datetime

# print(dir(datetime))
# print(dir(datetime.datetime))

## Print the current Date and time
print(datetime.datetime.now())

print("#" * 50)

print(datetime.datetime.now().year)
print(datetime.datetime.now().month)
print(datetime.datetime.now().day)
print("#" * 50)

## print start and end of the date

print(datetime.datetime.min)
print(datetime.datetime.max)
print("#" * 50)
## Print the current time

print(datetime.datetime.now().time().hour)
print(datetime.datetime.now().time().minute)
print(datetime.datetime.now().time().second)
print("#" * 50)

## print specific date
print(datetime.datetime(2000, 11, 7))