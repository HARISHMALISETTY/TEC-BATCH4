import json
# locations=["hyd","sec","gntr","bnglr","chennai"]

# file_1=open("locations.json","w")
# # json.dump(locations,file_1)
# print(type(locations))
# data=json.dumps(locations) #just cnverts into string
# print(type(data))
# file_1.write(data) #writes into the file
# file_1.close()

# file_2=open("locations.json","r")
# data=json.load(file_2)
# print(data)

# lc2=["nlr"]
# file3=open("locations.json","a")
# json.dump(lc2,file3)

#add nellore to existing locations

#opened file in readmode
existing_data=open("locations.json","r")
cnverted_exxisting_data=json.load(existing_data)
print(cnverted_exxisting_data)

new_location="nlr"
cnverted_exxisting_data.append(new_location)
print(cnverted_exxisting_data)

#opened file in write mode
file_open_writemode=open("locations.json","w")
json.dump(cnverted_exxisting_data,file_open_writemode)

