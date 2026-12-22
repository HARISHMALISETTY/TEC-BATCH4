# # ip="aaabbcccddddefggg"
# # # op="a3b2c3d4e1f1g3"
# # op=""
# # for i in ip:
# #     if i not in op:
# #         count=0
# #         for j in ip:
# #             if i==j:
# #                 count +=1
# #         op +=i+str(count)
# # print(op)       


# # ip="programming"
# # # op="prgrmmngoai"
# # vowels=""
# # consonants=""
# # for i in ip:
# #     if i in "aeiouAEIOU":
# #         vowels=vowels+i
# #     else:
# #         consonants=consonants+i
# # print(consonants+vowels) 



# # li1=[2,1,5,1,3,2]
# # k=3

# # window_sum=0
# # for i in range(k):
# #     window_sum+=li1[i]
# # max_window_sum=window_sum
# # start=0
# # for i in range(k,len(li1)):
# #     window_sum=window_sum+li1[i]-li1[i-k]
# #     if window_sum>max_window_sum:
# #         max_window_sum=window_sum
# #         start=i-k+1
# # print("maximum window :", li1[start:start+k])
# # print("maximum value is :", max_window_sum)

li=[2,3,4,5,6,7,8,9]
# # print consecutive sub lists of k size
# k=2
# n=0
# j=max(0,len(li)-k+1)
# for i in range(j):
#     sl=li[n:k]
#     n+=1
#     k+=1
#     print(sl)


k=int(input("enter the k value"))
for i in range(len(li)-k+1):
    print(li[i:i+k])