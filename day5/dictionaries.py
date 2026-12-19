# # student_info={
# #               "student_id":125435,
# #               "student_name":"karthik",
# #               "student_gender":"male",
# #               "student_age":19,
# #               "student_address":{
# #                                 "d.no":"3-9-25",
# #                                 "streetname":"james garden",
# #                                 "landmark":"water tank",
# #                                 "city":"Guntur",
# #                                 "pincode":522009
# #                               },
# #              "student_skills":['html','python','c','java']
# #               }
# # # print(type(student_info))
# # # print(student_info)
# # # print(student_info["student_name"])
# # # print(student_info["student_age"])
# # # print(student_info["student_address"]["city"])
# # # print(student_info["student_skills"][0])
# # # print(student_info.get("student_name"))

# # # print(student_info.keys())#prints list of keys from dictionary

# # # for key in student_info.keys():
# #     # print(key) #print all keys line by line by iterating

# # # print(student_info.values()) #prints list of values from dictionary

# # # for value in student_info.values():
# # #     print(value)

# # # print(student_info.items()) #prints list of key-value pairs as a tuple items from dictionary.

# # # for item in student_info.items():
# # #     print(item) 
# # #prints key-values pairs in tuple format line by line

# # for x in student_info:
# #     print(x)
# # #prints only keys line by line.

# # for y in student_info:
# #     print(student_info[y])
# #     #prints only values line by line.


# # movie_info={"movie_name":"varanasi"}

# # movie_info["movie_hero"]="Mahesh babu"
# # print(movie_info)

# # movie_info["movie_film_maker"]="SSR"

# # print(movie_info)

# # #to update value for existing key.
# # movie_info["movie_film_maker"]="S.S RAJAMOULI"

# # print(movie_info)

# # movie_info.update({"music_director":"keeravani","movie_hero":"MB"})

# # print(movie_info)

# # removed_item=movie_info.pop("music_director")
# # print(movie_info)
# # print(removed_item)
# # movie_info.clear()
# # print(movie_info)

# ip_names=[1,2,3,4,5]
# op2={x:x**2 for x in ip_names}
# # print(op2)

# students=['rahul','krishna','suresh']
# marks=[90,93,87]

# op3={students[i]:marks[i] for i in range(len(students))}
# print(op3)

products_info={"tv":3,"refrigerator":5,"ac":0,"washingmachne":0}

# op-->{"tv":"instock",
#       "refrigerator":"instock",
#       "ac":"outofstock",
#       "washingmachine":"outofstock"}

op={name:'instock'if quantity>0 else 'outofstock' for name,quantity in products_info.items()}
print(op)


studnet_marks={"rahul":90,"kiran":30,"kumar":85,"shiva":32}
# op->{"rahul":'pass','kiran':'fail','kumar':'pass','shiva':'fail'}

op_result={name:'pass' if marks > 35 else 'fail'for name,marks in studnet_marks.items()}
print(op_result)