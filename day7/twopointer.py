numbers=[10,20,30,40,50]
target=70
left=0
right=len(numbers)-1

while left<right:
    if numbers[left]+numbers[right]==target:
        print(numbers[left],numbers[right])
        left+=1
        right-=1
    elif numbers[left]+numbers[right]<target:
        left+=1        
    else:
        right-=1
        




# for i in range(len(numbers)):
#     for j in range(i+1,(len(numbers))):
#         if numbers[i]+numbers[j]==target:
#           print(numbers[i],numbers[j])