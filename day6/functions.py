# def sample():
#     print("hello world")
#     return 'thankyou'
#     print('byee')

# def sample1():
#     print("welcome ")

# # print(sample())
# # sample1()
# # sample1()
# # sample1()
# # sample1()



# def mobile():
#     print("welcome to samsung")
# # mobile()

# # def dynamic_mobile(mble_name):
# #     print(f"welcome to {mble_name}")

# # dynamic_mobile(input("enter mble name : "))

# # def display_mble_user(user,mble):
# #     print(f"{user} is using {mble} mobile")

# # display_mble_user(input("enter user name : "),input("enter mobile name :"))


# def cart_display(item1,item2,item3):
#     cart=[]
#     cart+=[item1,item2,item3]
#     print(f"cart items are {cart}")
# # cart_display('mobile','laptop','charger')

# def cart_display_1(user_name,app_name,*items):
#     print(f"{user_name} did shopping in {app_name}")
#     for item in items:
#         print(item)
# cart_display_1('harish','myntra','shoes','hoodie','tshirt')


# def studnet_info(**students):
#     print(students)

# studnet_info(stud1="ramu",stud2="lakshmi",stud3="srihaan")


# def billing(item1,item2,gst=0.5):
#     total=(item1+item2)+(item1+item2)*gst
#     print(f"total bill is {total}")

# billing(85,65)

#write a function to check whether given num is even or odd?

# def even_or_odd(num):
#     if num%2==0:
#         print("it is even")
#     else:
#         print("it is odd")

# even_or_odd(5)
# even_or_odd(10)
# even_or_odd(15)


#write a function to reverse given num?

def rev_num(num):
    op=0
    while num>0:
        ld=num%10
        num=num//10
        op=op*10+ld 
    return op

reversed_num=rev_num(125)
print(f"reversed num is {reversed_num}")