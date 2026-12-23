import json 
from getData import getData
def postData():
    user_name=input("enter the username : ")
    user_email=input("enter the useremail : ")
    user_pswd=input("enter the password : ")

    user_info={
                "u_name":user_name,
                "u_email":user_email,
                "u_pswd":user_pswd
               }
    print(user_info)
    existing_data=getData()
    existing_data.append(user_info)

    file_open_to_write=open("users.json","w")
    json.dump(existing_data,file_open_to_write,indent=4)