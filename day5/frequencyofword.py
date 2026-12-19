ip="python is easy and python is popular"

word=""
list_of_words=[]
for char in ip:
    if char!=" ":
        word+=char 
    else:
        list_of_words.append(word)
        word=""
if word!="":
    list_of_words.append(word)
print(list_of_words)