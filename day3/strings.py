# # str1="I LOVE MY INDIA"

# # # print(len(str1))


# # # print(str1[5])
# # # print(str1[9])

# # # print(str1[3:8])
# # # print(str1[:10])
# # # print(str1[4:])
# # # print(str1[2:10:2])
# # # print(str1[::2])
# # # print(str1[::])
# # # print(str1[::-1])

# # # print("hello"+ " "+"how"+ " "+"are"+" "+"you")

# # # print("--"*10)


# # # x="python"
# # # print(x)
# # # print(id(x))
# # # x="java"
# # # print(id(x))
# # # print(x)

# # # x="helloo"
# # # x[1]='k'
# # # print(x)


# # # print every character from the given string line by line
# # # print every character from the given string in reverse

# # #without range
# # ip1=input("enter the string : ")

# # for char in ip1:
# #     print(char)

# # #with range


# # x="yellow"
# # print(x.upper())
# # y="ORange"
# # print(y.lower())
# # print(x.isupper())

# # x="hello"
# # y=x.upper()
# # print(y)
# # print(x)
# # print(y.isupper())

# y="ORANGE"
# x=y.lower()
# print(x)
# print(y)
# print(x.isupper())


# #ip-->SOMethiNg
# #op-->somETHInG

# #print the count of vowels and consonents 
# #in the given strnig

# # str1="   wel  come   "
# # print(str1)
# # print(str1.strip())

# # list1=["hi",'hello','welcome']
# # op="-".join(list1)
# # print(op)
# # x="something213"
# # vowels=0
# # consonents=0
# # for i in x:
# #     if ('a'<=i<='z') or ('A'<=i<='Z'):        
# #             if i in "aeiouAEIOU":
# #                 vowels+=1
# #             else:
# #                 consonents+=1
# # print(vowels,consonents)

# # st1="Python Python is a programming language Python"

# # # op=st1.replace('Python', 'java')
# # # print(op)

# # op=st1.find("html",3)
# # print(op)
# # str1="something"
# # for i in range(0,len(str1)):
# #     for j in range(0,i+1):
# #         print(str1[j],end="")
# #     print()


# ip="sOmeThiNG12346"
# # op=_s-O_m_e-T-H_i-N-G
# op=""

# for x in range(0,len(ip)):
#  if 'a'<=ip[x]<='z' or 'A'<=ip[x]<='Z':
#     if ip[x].isupper():
#         op+=f"-{ip[x]}"
#     else:
#         op+=f"_{ip[x]}"
       
# print(op)


# str1="hello world every one"
# op="world hello"

# word=""
# result=""

# for char in str1:
#     if char!=" ":
#         word+=char 
#     else:
#         if word!=" ":
#             result=word+" "+result
#             word=""
        
# if word !="":
#     result=word+" "+result
# print(result)







