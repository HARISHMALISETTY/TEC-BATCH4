# try:
#     a=int(input("enter a value : "))
#     b=int(input("enter b value : "))
#     print(a/b)
# except ZeroDivisionError: #handling specifi exception
#     print("number can not divisible by zero")
# except ValueError: #handlin specific exception
#     print("only numbers allowed as input")
# except:#handle any other exception
#     print("something wen wrong")

# try:
#     name='rishi'
#     print(name1)
# except NameError:
#     print("variable is not defined yet")
# else:
#     print("no error occured")
# finally:
#     print("code execution is done")

try:
    names=['rishi','hidi','Ashok','meghana','greshma']
    print(names['ok'])
except IndexError:
    print("selected index is out of range")
except NameError:
    print("variable name is mismatch or may not defined yet")
except TypeError:
    raise TypeError("not correct data")