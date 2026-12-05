
## iterable is th object contain data dat can be iterated upon .
## Example of iterable (String, List, set, Tuple, dictionary)

## Iterator  Object used to iterate iterable using next()
## you can generate  Iterator using iter()

mystring = "salem"
#
# for letert in mystring:
#     print(letert, end= " ")

myiterater = iter(mystring)

print(next(myiterater))
print(next(myiterater))
print(next(myiterater))
print(next(myiterater))
print(next(myiterater))

