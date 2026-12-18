Tuple:
------
a tuple is a built-in datatype or non-primitve datatypes allows us to store multiple values in a single variable.

in prvs module, we learned about lists. lists allows us to store multiple values, modify elements , add new elements,and remove existing elements.

A tuple is also similar to a list but the main difference is that tuples are immutable.

immutable means that once we ccreate a tuple, we cannot modify its individual elements.


tuples can be created with ()

whenever we need to store a fixed values and should not be modified accidently then we can store them in a tuple.

eg: data=(1,2,3,4)

a tuple is useful when we want to represent a collection of values that should remain unchanged.

few examplew where we use tuples:
---------------------------------
1.GPS cordinates->(17.35678,78.56789)
2.RGB color values--->(255,0,0)
3.fixed system configurations


characterstics of a tuple:
---------------------------
1.ordered
2.immutable
3.allows duplicate values
4.allows heterogenous data
5.supports indexing


if we assign multiple values to a single variable without mentioning any ()or[]
then automatically they will store as a tuple.
this concept is called tuple packing.


Tuple indexing and operations:
-----------------------------
indexing means accessing the values of the tuples using their positions.
1.positive indexing
2.negative indexing

same like list indexing.

tuple slicing:
-------------
slicing means extracting a portion of a tuple

syntax: tuple_name[start:stop:step]

start-->starting index(included)
stop-->stopping index(excluded)
step-->num of positions to move each time.


*tuple supports traversing like a list asusual.

tuple operators:
----------------
1.concatenation(+)-->join two tuples
2.repetetion(*)-->repeates tuple elements
3.membership- in and not in-->operators checks whether 
element exists in a tuple

Built-in methods used in tuples:
-------------------------------
len()--->returns the num of elements.
max()--->returns the largest element
min()-->returns the smalled element
sum()-->returns the sum of numeric elements
sorted()--->return a new sorted list
any()-->returns True if atleast one element is truthy
all()-->returns True if all elements are truthy.

count()-->to count the occurance of specific element
index()-->returns the index position of the first occurance of specified element.

()

sets:
-----
set is used to store multiple unique values in single
variable.

set1={'mon','tue','wed','thurs'}

if we insert duplicate values into set, python will automatically removes the duplicates.

eg:
----
1.to store unique ids of products,students
2.to store unique ifsc codes,pincode,pannum,adhar num..
3.mainly in user registration

characterstics:
-------------
1.unordered -->sets donot maintin a guaranteed positional order.
so we can't access elements using index positions.
2.no duplicate elements.
3.Mutable, which means we can add and create the elements after creating them.
4.heterogenous elements
5.do not supports indexing and slicing.

to create empty set, we should use set() but not {}, bcaz it will treat it as a dictionary by default

also set() is used in type conversion as well.
to cnvert from list to set,tuple to set, string to set.

while cnverting from string to set, it will creates the set of random ordered of characters in string.