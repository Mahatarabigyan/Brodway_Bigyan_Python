# if(1==1):
#     print("this is if condition")
# elif(2==1):
#     print("this is elif 1")
# elif(1!=1):
#     print("this is elif 2")
# else:
#     print("this is else")
  
# marks = int(input("enter a number"))
# if marks >= 90:
#     print("Your grade is A+")
# elif marks >= 85:
#     print("your grade is A-")
# elif marks >= 80:
#     print("your grade is A")
# else:
#     print("you're failed ")




# total_percentage = 100
# if total_percentage>=90 and total_percentage <=100:
#     result = "Distinction"
# elif total_percentage >=60 and total_percentage<80:
#     result = "first division"
# elif total_percentage >=50 and total_percentage<60:
#     result = "second division"
# else:
#     if total_percentage ==39:
#         print("bad luck")
#         result="fail"
# print(result)



marks = 75
attendance = 60

if marks >= 50:
    print("You passed the exam.")
    
    if attendance >= 75:
        print("You are eligible for a certificate.")
    else:
        print("Not enough attendance for a certificate.")
else:
    print("You failed the exam.")

gender ="M"
data = "Male" if gender =="M" else "Female"

male =50
female=60
if male>=50:
    print("they are guided")

math = int(input("Enter marks for math: "))
science = int(input("Enter marks for science: "))
english = int(input("Enter marks for english: "))
computer = int(input("Enter marks for computer: "))
social = int(input("Enter marks for social: "))
nepali = int(input("Enter marks for nepali: "))
health = int(input("Enter marks for health: "))

total = math + science + english + computer + social + nepali + health
percentage = (total / 700) * 100

if percentage >= 90:
    grade = "A+"
    gpa = 4.0
elif percentage >= 80:
    grade = "A"
    gpa = 3.6
elif percentage >= 70:
    grade = "B"
    gpa = 3.2
elif percentage >= 60:
    grade = "C"
    gpa = 2.8
elif percentage >= 50:
    grade = "D"
    gpa = 2.4
else:
    grade = "F"
    gpa = 0.0

print("\n.....Result.....")
print("Total marks:", total)
print("Percentage:", percentage, "%")
print("Grade:", grade)
print("GPA:", gpa)