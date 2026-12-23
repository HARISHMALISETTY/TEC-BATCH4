# file_c=open("data.txt","x")

import json

# file_w=open("data.txt","w")
# file_w.write("python\n")
# file_w.write("java\n")


# file_a=open("data.txt","a")
# file_a.write("sql\n")

# file_a.close()

# file_1=open("data1.py","w")
# file_1.write([1,2,3])

# file_1.close()

# users=['rahul','ramu','raja','keerthi','suma']

# file_users=open("users.json","w")
# json.dump(users,file_users)
# file_users.close()

# file_users.write(users)

file_read_users=open("users.json","r")
op=json.load(file_read_users)
print(op)
print(type(op))

#dump vs dumps?
#load vs loads?