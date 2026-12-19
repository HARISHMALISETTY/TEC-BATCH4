students={
            "rahul":85,
            "kiran":90,
            "suresh":78,
            "ravi":95,
            "Arjun":82
         }
total=0
highest=0
for names,marks in students.items():
    total+=marks
    if marks>highest:
        highest=marks
        topper=names        
print(f"total marks:{total}")
print(f"average={total//len(students)}")
print(f"highest score is {highest}")
print(f"topper is {topper}")
