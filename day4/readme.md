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
        list_name.insert(index,element)

extend()-->adds multiple elements from another iterable to the end of
            the list
            list_name.extend([ele1,ele2,ele3])

2.update elements:
we can update an existing list element by accessing its index and assigning a new value.
list_name[index]=new_value

3.deleting elements:
--------------------
remove()-->deletes the first occurance of specific value

pop()-->deletes an element based on its index and returns the removed value

del-->del keyword deletes an element or a range of elements using their index positions
    del listnaame[1]
    del listname[2:5]

clear()-->removes all the elements from the list but keeps the list itself.

index()-->returns the index of an element
            list.index(value,start,stop)

count()-->counts the occurance of an element

sort()-->sorts elements

reverse()-->reverse the list

copy()-->creates shallow copy for the existing list

isinstance()-->it is a method to check the instance of given object

list comprehension:
-------------------
List comprehension is a shorter and simpler way to create a new list from an existing sequence.

normally,we use a for loop to create a list.
with list comprehension, we can write the same logic in single line.

syntax:
--------
[expression for item in sequence]

expression-->what value should be added to the new list
item-->vriable that recieves each value
sequence-->source of values,such as range() or an existing list.

eg:
----
[x for x in sequence]