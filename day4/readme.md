List: it is a non primitive datatype or one of the
data structure to store multiple values into a single variable.

instead of creating seperate variables for every value,
we can store all the values together in one list.

lists are denoted with []
for examples-->
prod1='mobile'
prod2='laptop'
prod3='watch'

we can take only one variable like below:
products=["mobile","laptop","watch"]

list can store heterogenous data.
the values in the list can be treat as elements.

charcterstics of list:
---------------------
1.every elements in the list are stores in order, so they have indexes.
2.lists are mutable.
3.Allows duplicates
4.Heterogenous

to create list-->list1=[1,2,'hello',3,5,2.3,True]
to access-->list1[index_num] 
+ve indexes starts from 0
-ve indexes starts from -1

list slicing:slicing is used to access a specific portion of a list.

syntax:list_name[start:end:step]

we can perform Adding,updating and deleting elements
1.Adding elements:
append()-->adds a single elements at the end of the list
insert()-->adds an element at a specfic index position.
extend()-->adds multiple elements from another iterable to the end of
            the list
2.update elements:
we can update an existing list element by accessing its index and assigning a new value.
list_name[index]=new_value
3.deleting elements:
remove()
pop()
del
clear()