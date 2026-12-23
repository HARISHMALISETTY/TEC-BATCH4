import json

def getData():
    file_open=open("users.json","r")
    existing_data=json.load(file_open)
    # print(existing_data)
    return existing_data

def getDataByUsername(userName):
    existing_data=getData()
    for user in existing_data:
        if user["u_name"]==userName:
            return user
        
