Time complexity:
------------------
Time complexity measures the growth rate of the execution time of an algorithm relative to input size.

We can measure Time complexity in 3 variants:
1.best-->(omega)
2.average-->(theta)
3.worst-->(big O)

Generally we will prefer big O notation to calculate
complexity of any code.

O(1)-->constant time---->The best 
O(log n)-->logarithmic time
O(n)-->linear time
O(nlogn)-->liearithmic time
O(nsqure)-->quadratic time
O(2pown)-->exponential time
O(n!)-->Factorial time--->The worst


O(1) < O(logn) < O(n) < O(nlogn) 
< O(nsquare) < O(2pown)
< O(n!)

O(1)-->if increase in input size, there won't be increase in the num of operations.

O(logn)-->elements divding into half everytime.

O(n)(linear time)-->operations depends on size of inputs.

O(nlogn)(linearthmic time)-->any O(logn) logic inside of any O(n) logic.

O(nsquare)(quadratic time)-->O(n)logic inside another O(n) logic

O(2pown)(exponential time)-->Any logic that increases the operations in 2 power of n times.

O(n!) (Factorial time)-->Travelling sales men problem
eg:generating all permutations of a string

i/p:5-->numof operation-->5!

space complexity:
----------------
space complexity measures the total amount of memory space an algorithm requires to run to completion relative to the input size.

here spaces were classified in 2 types:
1.input space
2.auxilary space

Input space means,memory is requireed to store the input data given to an algorithm.

Auxiliary space is the additional memory used by an algorithm while executing, excluding the memory occupied by the input data.

O(1)

O(n)

O(mxn)