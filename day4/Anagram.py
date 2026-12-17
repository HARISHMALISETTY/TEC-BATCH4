s1="wokloe"
s2="leokwoi"
is_anagram=True
if len(s1)!=len(s2):
    is_anagram=False
else:
    count1=0
    count2=0
    for i in s1:        
        for j in s1:
            if i==j:
                count1+=1
        for j in s2:
            if i==j:
                count2+=1                
    if count1!=count2:
        is_anagram=False
if is_anagram:
    print("Anagrams")
else:
    print("not Anagrams")
        
    
