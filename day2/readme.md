Assignment operators:
--------------------
To assign the values with and without performing any arithematic computation/calculation.

1.= assignment
2.+= add and assign
3.-= subtract and assign
4.*= multiply and assign
5./= divide and assign
6.//= floor division and assign
7.%= modular division and assign
8.**= take exponential and assign


Basically, statements in any programming language are classified into 3 types:
1.Normal statements
2.conditional statements
3.looping statements.

Statements which executes based on any condition
are said to be as conditional statements.

while defining the conditions we have multiple ways to
implement as per the requirement.
1.simple-if:
------------
In this scenario, statement/multiple statements/block of code  will executes only when condition becomes true.

syntax: 
-------
if(condition):
    statemen1
    statement2
    statement3


2.if-else
---------
whenever we want to execute alternative statement if condition becomes true or false, that time we can go with if-else.
it contains true block and false block.
if means true block and else means false block.
without if we can't write or use else here.
whenever if condition fails then automatically else block will executes.
else won't have any condition.

syntax:
------
if condition:
    //true block
else:
    //false block


3.if-elif-else
    whenevr we have multiple conditions to be check
    one after another if prvs one fails.
    then we can go with if-elif-else.
    it should have only one if but many elif as per
    the requirement.
    elif should have condition but not else as we know already.

    syntax:
    ------
    if cnd1:
        block-1
    elif cnd2:
        block-2
    elif cnd3:
        block-3
    else:
        false block.

4.nested-if
    if statement inside the another if.
    syntax:
    if cnd1:
        if cnd1.1:
            //t.block 1.1
        else:
            //f.block 1.1
    else:
        //f.block

1.when cndn1 passes then it will check cnd 1.1 if it is true then
t.block 1.1 will executes otherwise f.block 1.1 will executes.
2.if cnd1 fails then f.block will executes automatically


5.ternary operator:
    it can be treat as a conditional expression.
    when we have single line of code to be execute based on condition
    either it is true or false, then we can go with ternary instead 
    of if-else.

    

    syntax:
    ------
        "Truestattemnt" if cnditn else "False statemnet"
    eg:
    ----
        "hello" if True else "bye"
        o/p:"hello"

        "hi" if False else "bye"
        o/p:"bye"

we can assign the value to the variabe based on cndition
syntax:
-------
var_name=value1 if True else value2

matchcase:
-----------
executes the block of code by matching an expression or value
syntax:
-------

match expression:
  case x:
    code block
  case y:
    code block
  case z:
    code block
 case _ :
    default code block

for default match, we can use _ and that shoul be always at the last case.


looping statements:
------------------
statements which exectues in a repetetive manner or in a continuos loop based on the condition, they can said to be as looping statements.

to implement looping statements, we have few loops available in python:
1.for loop:
    for i in range(start,end,step):
        //block of code

    i-->iterator
    in-->membership operator
    range-->function to define the range for the loop

range(start,end,step)-->it is a function / method which decides from where to start and where to end.
start-->where to start
end

while loop:
----------
while loop completely depends on the conditions.
loop will iterates infinite time until condition gets satsfied. once condition fails loop automatically exists.

syntax:
-------
while cnd:
    //block of code.

#in while syntax-->we dont have variables to indicate
starting point and ending point like for loop.
#we should write those indicators additionally


control statements:
-------------------
to control the flow of loops we have few control statements available
1.break
2.continue.

break--->it will exists the loop on certain condition

continue-->it will skip the particular iteration in
a loop based on certain condition.

pass:-->pass will do nothing,  it will 
simply passes the block to next step until we replace that pass with block of code.

we can use pass in if block or else block for loop block or  while loop block or functions block as well.



