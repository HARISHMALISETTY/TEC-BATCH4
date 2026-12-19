def is_prime_func(num):
    is_prime=True
    if num<=1:
        is_prime=False
    else:
        count=0
        for i in range(2,num):
            if num%i==0:
                count+=1
                break 
        if count==0:
            is_prime=True
        else:
            is_prime=False
    return is_prime

# op=is_prime_func(int(input("enter the num: ")))
# if op:
#     print("its a prime num")
# else:
#     print("its not a prime num")

#print prime numbers in b/w 1to10
# for i in range(1,11):
#     if is_prime_func(i):
#         print(i)


#find the count of prime numbers in b/w 1 to 100
count=0
for i in range(1,101):
   if is_prime_func(i):
       count+=1
print(count)

#print first n prime numbers.

def prime(n):
    count=0
    num=2
    while count<n:
        for i in range(2,num):
            if num%i==0:
                break
        else:
            print(num, end=" ")
            count += 1
        num += 1
prime(20)                

