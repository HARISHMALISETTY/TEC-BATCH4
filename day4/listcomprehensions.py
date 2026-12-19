# #wap to create a list of first 5 numbers
# nums=[]
# for x in range(1,6):
#     nums.append(x)  
# print(nums)

# #using comprehensions

# # op=[x for x in range(1,6)]
# # print(op)

# op=['hello' for x in range(5)]
# print(op)

ip=[3,5,6,8,9,2,1,10]
op=[x**2 for x in ip]
print(op)

op1=[x**2 for x in ip if x%2==0]
print(op1)

ip_names=["suma","rama","krishna","balaji","shiva"]
#create a new list of uppercase of exisitng names in list.

op2=[x.upper() for x in ip_names]#list comprehension
op2=tuple(x.upper() for x in ip_names) #tuple comprehension
op2={x.upper() for x in ip_names}#set comprehension.
print(op2,type(op2))