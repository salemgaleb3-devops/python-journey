
###     looo with many iterators with zip()
## zip() return a zip object with contains all objects
## zip() length is the length of lowest object

list1 = [ 1, 2, 3, 4, 5 ]
list2 = ["A", "B", "C", "D"]
tuple1 = ("man", "woman", "girl", "boy")
dic1 = {"name": "salem", "Age": 26, "country": "Yemen"}

for item1, item2, item3, item4 in zip(list1,list2,tuple1,dic1):

    print(f"list1: {item1}")
    print(f"list2: {item2}")
    print(f"tuple1: {item3}")
    print(f"item4: {item4} => {dic1[item4]}")








# ultametelist = zip(list1, list2)
#
# print(ultametelist)
#
# for item in ultametelist:
#     print(item)
