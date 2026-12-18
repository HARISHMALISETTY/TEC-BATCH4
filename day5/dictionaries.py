student_info={
              "student_id":125435,
              "student_name":"karthik",
              "student_gender":"male",
              "student_age":19,
              "student_address":{
                                "d.no":"3-9-25",
                                "streetname":"james garden",
                                "landmark":"water tank",
                                "city":"Guntur",
                                "pincode":522009
                              },
             "student_skills":['html','python','c','java']
              }
# print(type(student_info))
# print(student_info)
# print(student_info["student_name"])
# print(student_info["student_age"])
print(student_info["student_address"]["city"])
print(student_info["student_skills"][0])