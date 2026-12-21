list1=['abc','def','hello','hi']
def cnvrt_to_upper(x):
    return x.upper()
op=map(cnvrt_to_upper,list1)
print(list(op))

nums=[10,12,6,8,10]

def double(num):
    return num*num
op1=map(double,nums)
print(list(op1))

list3=[125,244,126,121,950,149,547]

# def test_even(x):
#     if x%2==0:
#         return True
# op2=filter(test_even,list3)
# print(list(op2))

op3=list(map(lambda x: x%2==0,list3))
print(op3)


