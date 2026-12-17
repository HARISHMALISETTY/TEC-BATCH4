# # # list1=['biryani','icecream','cooldrink']

# # # #lets add chicken 65 into existing element

# # # list1.append('chicken65')

# # # # print(list1)

# # # #update biryani to chicken biryani
# # # list1[0]='chickenbiryani'
# # # # print(list1)

# # # #update multiple items at a time
# # # list1[1:3]=['choclate-icecream','sprite-cooldrink']

# # # # print(list1)
# # # list1.insert(0,'soup')
# # # print(list1)

# # # x=['apple','mango','orange']
# # # x.extend(['grapes','pineapple','watermelon'])
# # # print(x)


# # list1=['hyd','chennai','kerala','banglore','mysore','mumbai','delhi']

# # # list1.remove('kerala')
# # # op=list1.pop(4)
# # # del list1[3] #removes 3rd indexed element
# # # del list1[2:5] #removes range from 2 to 4
# # # list1.clear()
# # # print(list1)
# # # print(op)

# # #memebership operators in and not in 

# # # x=[10,20,30,50]
# # # print(25 not in x)

# # x=['amazon',123,'flipkart',123,'myntra','nykaa']


# # # print(x.index(123,2))
# # # print(x.count(123))

# # nums=[2,1,5,84,39,23,12]
# # # nums.sort() # sort in ascending order
# # # nums.sort(reverse=True) #sort in reversing order
# # # nums.reverse()
# # nums1=nums.copy()
# # # print(nums1)

# # # nes_list=[1,2,3,[3,4,5]]
# # # print(nes_list[3][1])


# # a1=[1,2,3,[4,5,6]]
# # a2=a1.copy()
# # a3=a1.copy()

# # a3[3][2]='hello'


# # print(a2)
# # print(a1)
# # print(a3)

# # x1=123
# # print(isinstance(x1,int))

# # nl1=[1,2,3,[4,12,13],14,15,[5,6]]
# # for num in nl1:
# #     if (isinstance(num,list)):
# #         for x in num:
# #             print(x)
# #     else:
# #         print(num)


# screen1=[
# [1,1,1,1,1],
# [1,0,1,0,1],
# [0,0,1,1,0],
# [1,0,0,0,1]
# ]

# total_num_of_seats=0
# tickets_booked=0
# tickets_not_booked=0
# for row in screen1:
#     if isinstance(row,list):
#         total_num_of_seats+=len(row)
#         for seat in row:
#             if seat==1:
#                 tickets_booked+=1
#             else:
#                 tickets_not_booked+=1
# print(f"number of total seats in theatre:{total_num_of_seats}")
# print(f"seats which are booked :{tickets_booked}")
# print(f"number of unreserevd seats:{tickets_not_booked}")


# nums=[10,20,12,14,1,3,-8,4]

#find largest and smallest from given list
# large=nums[0]
# small=nums[0]
# for i in nums:
#     if i<=small:
#         small=i
#     elif i>large:
#         large=i
# print(f"largest number is:{large}")
# print(f"smallest number is:{small}")


#to find the second largest num in given list of numbers.
# nums=[0,12,12,13,13,11,10,1,4,9]
# largest=nums[0]
# second_largest=nums[0]
# for num in nums:
#     if num>largest:        
#         second_largest=largest
#         largest=num
#     elif num>second_largest and num!=largest:
#         second_largest=num
# print(f"largest is {largest},second_largest is {second_largest}")



# los=['hi','hello','some','type','kind','coming']
# #find second largest string in given list


#write a program to remove the duplicates in given list.

# nums1=[10,20,30,30,10,40,45,54,45,65,76,12,20,20]
# new_list=[]

# for num in nums1:
#     if num not in new_list:
#         # new_list.append(num)
#         new_list+=[num]

# print(new_list)

#create new list by adding 3 for every num in the list

# for num in nums1:
#     new_list+=[num+3]
# print(new_list)

# nums2=[1,2,0,3,4,0,0,6,7,8]
# result=[]
# count=0
# for num in nums2:
#     if num!=0:
#         result+=[num]
#     else:
#         count+=1
# for x in range(0,count+1):
#     result+=[0]
# print(result)

# new_nums=[1,2,3,5,6]
# n=len(new_nums)+1
# expected_sum=n*(n+1)//2
# print(expected_sum)
# actual_sum=0
# for num in new_nums:
#     actual_sum+=num
# missing_value=expected_sum-actual_sum
# print(f"missing value is {missing_value}")

li_nums=[10,11,12,14,15,16,17]

start=li_nums[0] #smallest num from list 
end=li_nums[-1] #largest num from list
expected_sum=((end*(end+1)//2)-((start-1)*start)//2)
actual_sum=0
for num in li_nums:
    actual_sum+=num
missing_value=expected_sum-actual_sum
print(f"missing value is {missing_value}")
