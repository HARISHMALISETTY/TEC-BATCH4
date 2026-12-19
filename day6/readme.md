Function:
---------
A function is a reusable block of code designed to perform a specific task.

instead of writing the same code repeatedly, we can write it once inside a function and execute it whenever required.

Realtime examples:
--------------------
1.Add to cart function in ecommerce
2.search function in youtube which performs searching
functionality.
3.display reels function to display the reels in instagram.

instead of creating logic seperatley, we can create seperate functions for each operation or feature.

Advantages of functions:
------------------------
1.code reusability-->write once and use multiple times
2.code readability-->makes a program easier to understand
3.Modularity-->divides a large program into smaller parts.
4.Easy debugging-->errors can be identified and fixed in smaller sections.
5.Easy maintenance-->changes can be made in one place instead of multilpe places

syntax:
-------
def is a keyword will use to define a function.

def fun_name():
    //code1
    //code2
    //code3
    return 'anything' //optional.
if we won't write return then function returns none by deault.

A function never executes until we call or invoke it.
calling a function-->func_name()
The statements after the return will never executes.

def fun_name(x,y):
    print(x+y)
fun_name(4,5)

x,y are parameters.
4,5 are arguements.
we can make function is a dynamic by using arguments and parameters.

number of parameters should be equal to number of arguements and also their positions should match exactly.


Functions are classified into 2 types:
1.builtin functions-->functions which were already predefined by python.
we can simply call them by their name.

2.userdefined functions-->functions which will be define by user as per the requirement.


1.positional arguements
2.arbitrary args(*args)-->stores the arguments in tuple
3.keyword-arbitray args(**args)-->store the args in dictionary of key-value pairs
4.default parameter