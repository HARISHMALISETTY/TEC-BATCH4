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
5.lambda function-->simplest and shortest form of a function, we can use when we have single line of logic.
here we will use lambda keyword instead of def keyword to define lambda function.

Lambda function doesn't have any name, so it is also said to be anonymous function.

A Module is a python file containing reusable code such as functions,variables and classes.

In simple words, a module is a .py file that we can import and use in another python program.

two types of modules -->
1.user defined-->modules defined by the user as per the requirement.
2.built-in-->python modules which are already available in python library.

we have few builtin modules-->
1.math-->Mathematical operations--> import math
2.random-->generate random values--->import random
3.os-->interact with operating system-->import os
4.sys-->Access python runtime information-->imports sys
5.statistics-->statistical calculations-->import statistics.


In math, we have sqrt()-->to give square root of a num-->
math.sqrt(9)
pow()--> to calcualte power to num-->math.pow(2,3)
pi-->to give pi value-->math.pi


in random module-->
random.randint(1,100)-->generates random numbers in b/w 1 and 100.


organizing multiple modules in a specifid directories is called packaging.

A package is a directory contains multiple modules which are nothing but .py files.

In builtin functions, we have few functions
commonly used to process collections such as  
lists and tuples.

map()--> this function will applies a given function to every element in an iterable and returns a map object containing the results.

syntax: map(function,iterable)

filter()-->this function selects the elements from an iterable based on a condition

it keeps only the elements for which the function retursn True.

filter(function,iterable.)

zip()-->this function combines elements from 2 or more
iterables position  by position.

zip(iterable1,ieterable2,...)