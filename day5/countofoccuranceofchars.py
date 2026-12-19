ip1=input("enter the string :")

#hello

op={}
for char in ip1:
    if char in op:
        op[char]+=1
    else:
        op[char]=1
print(op)