#
# Errors And Exceptions Raising
# [1] Exceptions Is A Runtime Error Reporting Mechanism
#
# [2] Exception Gives You The Message To Understand The Problem
#
# [3] Traceback Gives You The Line To Look For The Code in This Line
#
# [4] Exceptions Have Types (SyntaxError, IndexError, KeyError, Etc...)
#
# [5] Exceptions List https://docs.python.org/3/library/exceptions.html
#
# [6] raise Keyword Used To Raise Your Own Exceptions

# x = -10
#
# if x < 10:
#
#     raise Exception(f"The number {x} is less than 10")  ## انت الذي تحدد الخطاء لكي لا يكتمل الكود
#
# else:
#     print(f"The number {x} is Greater than 10")
#
# print("print after the if ")


name = "10"

if type(name) != int :

    raise ValueError(f"The name {name} is not an integer") ## انت الذي تحدد الخطاء لكي لا يكتمل الكود

print("print after the if ")
