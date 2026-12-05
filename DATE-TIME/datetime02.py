
####      https://www.bairesdev.com/tools/strftime/  #########
## format date and time by strftime

import datetime

mybrithdaye = datetime.datetime(2000, 11, 7)

print(mybrithdaye)
print(mybrithdaye.strftime("%a"))
print(mybrithdaye.strftime("%A"))
print(mybrithdaye.strftime("%b"))
print(mybrithdaye.strftime("%B"))
print(mybrithdaye.strftime("%Y"))
print(mybrithdaye.strftime("%d %B %Y"))