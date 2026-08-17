print("===================================")
print("          STUDENT REPORT")
print("====================================")


Student= input("Enter student name:")


Maths=int(input("enter MATHS total:"))
Science=int(input("enter SCIENCE marks:"))
Social=int(input("enter SOCIAL marks:"))
English=int(input("enter ENGLISH marks:"))

print("Student",Student)

total=Maths+Science+Social+English
print("Total:",total,"/400")
average=total/4
print("Your Percentage:",average)

if(Maths>50):
     print("Maths:pass")
if(Maths<50):
    print("Maths:fail!")
if(Science>50):
     print("Science:pass")
if(Science<50):
    print("Science:fail!")
if(Social>50):
     print("Social:pass")
if(Social<50):
     print("Social:fail!")
if(English>50):
    print("Englis:pass")
if(English<50):
    print("English:fail!")

if Maths < 40 or Science < 40 or Social < 40 or English < 40:
    print("Result=FAIL")
else:
    print("Result=PASS")

print("===============================")
