import json
"""class student:
    def __init__(self,rollno,name):
      self.rollno = rollno
      self.name = name

s1=student(123,"ram")
s2=student(124,"riya")"""
try:
    with open("students.json","r") as file:
        student= json.load(file)
except:
    student =[]

enternewdata=input("do u want enter new data , type yes or no").lower()
if enternewdata == "yes":
       enterroll=input("enter roll no")
       entername=input("enter name ")
       student.append({
           "rollno":int(enterroll),
           "name":entername
       })



with open("students.json",'w') as file:
    json.dump(student,file)
print(file.closed)
with open("students.json",'r') as file:
   student_data = json.load(file)
print(student_data)
while True:
    userroll=input("enter your vaild rollno")
    if userroll.isdigit() and len(userroll) == 3:
        userroll=int(userroll)
        break
    print("rollno should be of 3 digit")



while True:
    phoneno = input("enter  a vaild phone numnber")
    if phoneno.isdigit() and len(phoneno) == 10 :
        phoneno = int(phoneno)
        break
    print("phoneno should be of 10 digit")
fetch=False    
for data in student_data:
    if data["rollno"] == userroll :
        data["phoneno"] = phoneno
        fetch = True
        break

if fetch:
    with open("students.json","w") as file:
        json.dump(student_data,file,indent=4)   

    print("phoneno successfully added")   
    file.closed
    print(student_data) 
else:
    print("roll no doesnot exists")
