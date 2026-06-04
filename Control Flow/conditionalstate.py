'''conditional statement for age'''
# age = int(input("enter your age: "))
# if(age >= 18):
#     print("you're eligible for driving licence")
# else:
#     print("you're not eligible for licence")
'''if statement'''
# num = 4
# if(num>2):
#     print("greater  than 2")
#     if (num>3):
#         print("greater than 3")
#here both stateement gets executed
'''elif statement'''
# num = 4
# if(num>2):
#     print("greater  than 2")  #indentation  
# elif (num>3):
#         print("greater than 3")
#here only 1 statement  executed

'''practice quiz'''
# marks = int(input("enter your marks: "))
# if(marks >= 90):
#       print("Grade: A")
# elif(90>marks>=80):
#       print("Grade : B")
# elif(80>marks>=70):
#       print("Grade : C")
# elif(70>marks):
#       print("Grade : D")

'''nesting'''
age = int(input("enter your age: "))
if(age>=18):
    if(age>=80):                 #nesting
        print("cannot drive")
    else:
        print("can drive")

else:
    print("can't drive")         

