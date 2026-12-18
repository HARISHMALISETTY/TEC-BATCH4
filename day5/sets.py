# # # set1={12,13,9,3,8}
# # # print(set1)

# # # website_visitors={"harish","mohan","babu","nikitha","babu","mohan","nikitha","harish","harish","lakshmi"}

# # # print(website_visitors)

# # set2={1,2,'abc','hike'}
# # # print(set2)

# # str1="something"
# # set3=set(str1)
# # print(set3) #creates set of random characters frm the string

# set1={1,5,6}
# set1.add(8)
# # print(set1) #updates the existing set but not creating new set.

# set2={'red','green','blue'}
# # set2.update("orange") #adds each char seperately in random order
# # set2.update([2,4,5]) #add elements in random order
# # set2.update(25) #throws typeerror bcz int is not iterable
# # set2.update({4,5,6}) #add elements in random order
# # print(set2)

# # set2.remove('red')
# # set2.remove('orange')  #throws keyerror bcaz element is not exists there.
# # set2.discard('blue') #removed the blue
# # set2.discard('orange') #doesn't throws error even element is not exists.
# # op2=set2.pop() #removes random element and returns the same.
# # print(op2)
# # set2.clear() #clears everything and makes set empty.
# # print(set2)

# set3={3,6,'apple',7,'red',8,9,10}
# print(len(set3))

# # for x in set3:
# #     print(x)



A={12,14,'hello','Meghs','harish',15}
B={13,15,'hello','harish','Meghs',11,10}

# print(A|B)#prints values from both the sets but ignores the repetetion.
# print(A.union(B))
# print(A&B)#gives only common values from both sets
# print(A.intersection(B))
# print(B-A)#removes elements in B which are common from A and viceversa
# print(B.difference(A))
# print(A^B) #prints the uncommon elements from the both sets.

fs1=frozenset({3,4,5})
print(type(fs1))
# fs1.add(5) #doesn't allows adding element by throwing attribute error.
# fs1.remove(4) #doesn't allows removing element by throwng attribute error.