# x=(2,4,5,6)
# # print(x[2])
# # print(x[-2])

# # print(len(x))

# # x[0]=150
# #tuple won't allows updating existing values .

# ip1='vijay','ajay','parajay'
# # print(ip1)

# v1=(1,2,3) #tuple with multiple values
# v2=(1,) #tuple with single value

# # print(type(v1),type(v2))

# l1=[2,3,4,5]

# # print(type(l1))

# t1=tuple(l1)
# # print(type(t1))

# str1="python"
# l2=list(str1)
# # print(l2)
# t2=tuple(str1)
# # print(t2)

# #tuple packing
# cart="shirt","watch","shoes","perfume"
# # print(cart)

# #tuple unpacking
# x,y,*z=cart 
# # print(x) #will store 0th indexing value
# # print(y) # will store 1st indexing value
# # print(z) #z will store remaining elements as a list
# # print(a)

# #concatination:
# tp1=('mon','tue','wed')
# #add one day in exisiting tuple
# tp2=tp1+('thurs',)
# print(tp2)
# #add multilpe values in singl tuple

# tp3=tp2+('fri','sat','sun')
# print(tp3)

# #repetetion

# tpx=('b+ve','o+ve','ab-ve','o-ve')
# opx=tpx*3
# print(opx)  #repeates elements in a tuple 3 times.

nums=(1,34,12,8,7,24)
# print(len(nums))
# print(max(nums))
# print(min(nums))
# print(sum(nums))
# print(sorted(nums)) #returns list by sorting

print(any((0,0,0,0,34,0,0,0))) 
#True bcz of atleast one truth value
print(all((0,0,0,0,34,0,0,0))) 
#False bcz of not having all truth values.

nums1=(3,5,6,5,4,5,6,7)
print(nums1.count(5)) #3
print(nums1.count(15)) #0

# print(nums1.index(5))