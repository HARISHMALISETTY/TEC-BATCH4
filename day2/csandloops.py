# # # # print("statement1")
# # # # print("sattement2")
# # # # # if not True:
# # # # if 10:
# # # #     print("statement3")
# # # #     print("statement4")
# # # # print("statement5")

# # # # if not True:
# # # #     print("True statement")
# # # # else:
# # # #     print("False statement")


# # # #check whether num is positive or negative.
# # # # ip=int(input("enter the number : "))
# # # # if ip>0 and ip!=0:
# # # #     print(f"{ip} a positive num")
# # # # else:
# # # #     print(f"{ip} a negative num or zero")

# # # #implement a atm withdrawl operation using if-else.
# # # #1.if withdrwal amount is greater then blnce then
# # # #should display insufficient blnce
# # # #.if withdral amnt is less than blcne then amount can be
# # # #disburse and should display the remainng blnce.

# # # # balanceAmount=50000
# # # # withdrawlAmount=int(input("enter the amount to be withdrawan:"))


# # # # if withdrawlAmount>balanceAmount:
# # # #     print("insufficient balnce")
# # # # else:
# # # #     print("Amount withdrwn successfully")
# # # #     print(f"Remaining balnce is {balanceAmount-withdrawlAmount}")




# # # """
# # # eamcet rank is greaterthan 1lkh-->tier-3 college
# # # eamcet rank is greaterthan 70k and lessthan 1lkh-->tier2college
# # # eamcet rank is greaterthan 40k and lessthen 70k-->tier-1 college
# # # eamcet rank is lessthan40k then-->universities
# # # if eamcet fail-->management or degree

# # # """

# # # # eamcet_rank=int(input("enter the eamcet rank : "))

# # # # if  eamcet_rank<=150000 and eamcet_rank>=100000:
# # # #     print("tier-3 college")
# # # # elif eamcet_rank>=70000 and eamcet_rank<=100000:
# # # #     print("tier-2 college")
# # # # elif eamcet_rank>=40000 and eamcet_rank<=70000:
# # # #     print("tier-1college")
# # # # elif eamcet_rank>0 and eamcet_rank<40000:
# # # #     print("universities")
# # # # else:
# # # #     print("management or degree college")

# # # # stored_pin=5698
# # # # user_pin=int(input("enter the pin"))
# # # # if stored_pin==user_pin:
# # # #     balanceAmount=50000
# # # #     withdrawlAmount=int(input("enter the amount to be withdrawan:"))
# # # #     if withdrawlAmount>balanceAmount:
# # # #         print("insufficient balnce")
# # # #     else:
# # # #         print("Amount withdrwn successfully")
# # # #         print(f"Remaining balnce is {balanceAmount-withdrawlAmount}")
# # # # else:
# # # #     print("incorrect pin")

# # # # if temp is lessthan 20 then it is too cool otherwise its too hot

# # # # temp=25
# # # # print("its too cool")if temp<20 else print("its too hot")

# # # #WAP to find largest num in given 2 nums using ternary operator

# # # #a=5
# # # #b=13
# # # # print("a is largest") if a>b else print("b is largest") 
# # # #largest=a if a>b else b 
# # # #print(f"{largest} is the largest number")

# # # #using nrml cnditional statements wap to find the largest num
# # # #among 3 numbers


# # # # a=int(input("enter num a : "))
# # # # b=int(input("enter num b : "))
# # # # c=int(input("enter num c : "))
# # # # if a>b:
# # # #     if a>c:
# # # #         print(f"{a} is larger")
# # # #     else:
# # # #         print(f"{c} is larger")
# # # # else :
# # # #     if b>c:
# # # #         print(f"{b} is larger")
# # # #     else:
# # # #         print(f"{c} is larger")


# # # # if a>b and a>c:
# # # #     print("a is largest")
# # # # elif b>c and b>a:
# # # #     print("b is largest")
# # # # else:
# # # #     print("c is largest")


# # # print(f"""
# # # PIZZA MENU:
# # # -----------
# # # 1.veg pizza
# # # 2.nonveg pizza
# # # 3.burger
# # # 4.sandwich
# # # """)
# # # choice =int(input("enter the choice : "))

# # # match choice:
# # #     case 1:
# # #         print("u choosed veg pizza")
# # #     case 2:
# # #         print("u chooses nonveg pizza")    
# # #     case 3:
# # #         print("u choosed burger")
# # #     case 4:
# # #         print("u choosed sandwich")
# # #     case _:
# # #         print("choose the items from the menu")

# # # print hello 10 times.
# # # for x in range(10,16):
# # #     print("hello")

# # # for x in range(1,10,2):
# # #     print(x)

# # """
# # 1.hello
# # 2.hello
# # 3.hello
# # 4.hello
# # 5.hello
# # """

# # # for i in range(1,6,2):
# # #     print(f"{i}.hello")

# # #to go from 1 to 6-->1,6

# # #to go from 6 to 1-->6,0,-1
# # # for i in range(6,0,-1):
# # #     print(i)

# # #print multiplication table
# # # i/p=2
# # # o/p=2x1=2
# # #     2x2=4
# # #     2x3=6
# # # .
# # # .
# # # .
# # # .2x10=20
# # # ip=5
# # # for x in range(1,11):
# # #     print(f"{ip}X{x}={ip*x}")

# # #sum of the first n numbers
# # # n=int(input("enter the num"))
# # # sum=0
# # # for x in range(1,n+1):
# # #     sum+=x
# # # print(sum)

# # # sum of the squares of n natural numbers
# # # n=int(input("enter the num"))
# # # sum=0
# # # for x in range(1,n+1):
# # #     sum+=x**2
# # # print(sum)

# # for i in range(1,51):
# #     # print(i)
# #     if i%3==0 and i%5==0:
# #         print(f"{i}-fizz buzz")
# #     elif i%5==0:
# #         print(f"{i}-buzz")
# #     elif i%3==0:
# #         print(f"{i}-fizz")
# #     else:
# #         print(i)

# # n1=5 # where to start
# # while n1>0:
# #     print("hello")
# #     n1-=1 #how to make a step

#     # 5,4,3,2,1


# #print first 10 natural numbers using while loop

# # n=10
# # while n>0:
# #     print(n)
# #     n-=1

# #print sum of first n numbers

# # n=5
# # sum=0
# # while n>0:
# #     sum+=n
# #     n-=1
# # print(sum)

#     #1.n=5, sum=5
#     #2.n=4, sum=9
#     #3.n=3, sum=12

# #1.ip=25845 
# # op-->count=5

# # #ip=5464564654
# # op-->10

# # ip=5478901258
# # count=0
# # while ip>0:
# #     ip=ip//10
# #     count+=1
# # print(count)



# #print the sum of the digits from given num
# # ip=258 -->op=15
# # ip=12-->3

# # ip=256
# # sum=0
# # while ip>0:
# #     ld=ip%10
# #     sum+=ld 
# #     ip=ip//10
# # print(sum)


# #wap to reverse the given num

# # ip1=251
# # op=0
# # while ip1>0:
# #     ld=ip1%10
# #     ip1=ip1//10
# #     op=op*10+ld 
# # print(op)


# if True:
#     pass
# if True:
#     print('hello')
# for x in range(1,10):
#     pass




