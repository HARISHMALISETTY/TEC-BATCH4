#define a function to perform addition
def addition(a,b):
    return a+b 
op=addition(2,3)

addition1=lambda a,b:a+b
op1=addition1(4,6)
# print(op1)

#in lambda it will returns value by default, no need to
# mentiorn return statement.

y=125
def demo():
    x=12
    print(x)
    print(y)
demo()
# print(x)

#x is defined inside the function.
#so it will be having function scope/local scope
#bcaz of having local scope, 
#x can be called as a local  variable.

#y is defined outside of the function,so it will be having
#global scope,so that variable is a global variable.