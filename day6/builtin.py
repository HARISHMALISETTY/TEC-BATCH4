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