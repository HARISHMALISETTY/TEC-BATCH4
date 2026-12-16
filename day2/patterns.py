# # for i in range(1,6):
# #     for j in range(1,i+1):
# #         print('*',end='')
# #     print()

# """
# 1
# 12
# 123
# 1234
# 12345
# """

# # for i in range(1,6):
# #     for j in range(1,i+1):
# #         print(j,end='')
# #     print()



# for i in range(1,6):
#     for j in range(0,i+1):
#         print(i+j,end='')
#     print()

# """
# 1
# 12
# 234
# 3456
# 45678
# 5678910

# """

# for i in range(1,7):
#     for j in range(i-1,i+i-1):
#         print(j+1,end='')
#     print()

# """    
# 1
# 23
# 345
# 4567
# 56789
# 67891011
# """

"""
    *
   **
  ***
 ****
*****

"""

# n=5
# for i in range(1,n+1):
#     for j in range(i,n):
#         print(" ",end="")
#     for j in range(1,2*i):
#         print("*",end="")
#     print()


# for i in range(5,0,-1):
#     for j in range(1,i+1):
#         print("*",end=" ")
#     print()    


n=6
for i in range(n-1,0,-1):
    for j in range(i,n):
        print(" ",end="")
    for j in range(1,i+1):
        print("*",end="")
    print()
