import json
from getData import getData,getDataByUsername
from postData import postData
while True:
    print("1.get data \n")
    print("2.post data \n")
    print("3.get data of any user \n")
    choice=int(input("enter the choice : "))
    if choice==1:
        getData()
        break
    elif choice==2:
        postData()
        break
    elif choice==3:
        userName=input("enter the username : ")
        userdetails=getDataByUsername(userName)
        if userdetails:
            print(userdetails)
        else:
            print("user does not exists")
        break
    else:
        print("invald choice")
        break
        




