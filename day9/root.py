import csv 

# file=open("employees.csv","r")
# data=csv.reader(file)
# next(data) #skips the header


# for row in data:
#     print(row)
# file.close()

# with open("employees.csv","r") as file:
#     reader=csv.DictReader(file)

#     print(reader.fieldnames) #print only keys in a list.

#     for row in reader:
#         print(row)


# with open("employees.csv","w",newline="")as file:
#     writer=csv.writer(file)

#     writer.writerow(["id","name","age","department","city"])
#     writer.writerow(["1","rahul",25,"EEE","Guntur"])

# with open("employees.csv","w",newline="") as file:
#     writer=csv.writer(file)
#     writer.writerows([
#                     ["id","name","city"],
#                     [1,"mohan","bnglr"],
#                     [2,"bharath","chittoor"],
#                     [3,"vamsi","vizag"]
#    ])

    
# try:
#     fields = ["id", "name", "department", "age", "salary", "city"]
#     with open("employees.csv", "w", newline="") as file:
#         writer = csv.DictWriter(file, fieldnames=fields)
#         writer.writeheader()
#         writer.writerow({
#             "id": 101,
#             "name": "Rahul",
#             "department": "IT",
#             "age": 25,
#             "salary": 45000,
#             "city": "Hyderabad"
#     })
# except:
#     print("something went wrong")
# else:
#     print("data inserted into file successfully")

#appending a row to existing data
# try:
#     with open("employees.csv","a",newline="")as file:
#         writer=csv.writer(file)
        
#         writer.writerow([102,"Mohan","EEE",22,75000,"Guntur"])
# except:
#     print("something went wrong")
# else:
#     print("data added successfully")

# try:
#     with open("employees.csv","a",newline="") as file:
#         writer=csv.writer(file)
#         writer.writerows([
                   
#                     [103,"Charan","EEE",25,78000,"Guntur"],
#                     [104,"sai","ECE",27,85000,"chittor"]
#         ])
# except:
#     print("something went wrong")
# else:
#     print("rows added succefully in file")



try:
    fields = ["id", "name", "department", "age", "salary", "city"]
    with open("employees.csv", "a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        
        writer.writerow({
            "id": 106,
            "name": "Suresh",
            "department": "IT",
            "age": 27,
            "salary": 65000,
            "city": "Hyderabad"
    })
except:
    print("something went wrong")
else:
    print("data added into file successfully")