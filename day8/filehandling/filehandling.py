# file_data=open("student.txt","r")
# op=file_data.read()
# print(op)

# file_data1=open("orders.txt","w")
# file_data1.write("Name:Harish\n")
# file_data1.write("OrderNo:123\n")

# file_data1.close()

# file_data2=open("orders.txt","a")
# file_data2.write("orderstatus:ontheway")
# file_data2.close()

# Creating file if doesn't exists
# file_data3=open("transactions.txt","x")

# file_data3=open("transactions.txt","w")
# file_data3.write("order1:delivered\n")
# file_data3.write("order2:ontheway\n")

# file_data3.close()

file_data4=open("cities.txt","x")
file_data4.write("name:hyd\n")
file_data4.write("name:bnglr\n")

file_data4.close()