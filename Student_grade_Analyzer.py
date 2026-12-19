name=input("Enter student name:")
roll_no=int(input("Enter roll no:"))
print(name)
print(roll_no)
#marks
marks=[]
for i in range(3):
    mark=int(input("Enter marks:"))
    marks.append(mark)
#total of marks
total=sum(marks)
print(total)
#avg of marks
avg=total/len(marks)
print(avg)
#grade 
if avg >=75:
    print("grade A")
elif avg >=65:
    print("grade B")
elif avg >=55:
    print("grade C")
elif avg >=45:
    print("grade D")
else:
    print("fail")
# pass or fail
if min(marks)>35:
    print("pass")
else:
    print("fail")
#overall performance
student={"Name":name,
"Roll_no":roll_no,
"Total":total,
"Avg":avg}
print(student)