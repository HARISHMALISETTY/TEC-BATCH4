ip=input("Enter the string:")

for i in ip:
    count=0
    for j in ip:
        if i==j:
            count+=1
    if count==1:
        break
print(f"non-repeating char is {i}")
    