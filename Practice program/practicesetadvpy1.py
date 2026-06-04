'''write a program to open 3 files and if any these  files are not present
a message without exiting the program must be printed '''
# try:
#     with open("1.txt","r") as f:
#      print(f.read())
# except Exception as e:
#    print(e)   


# try:
#    with open("2.txt","r") as f:
#      print(f.read())
# except Exception as e:
#    print(e)
# try: 
#    with open("3.txt","r") as f:
#      print(f.read())
# except Exception as e:
#    print(e)
# print("Thank you ") #to show that program is not crashed

'''write a program to print  3rd,5th and 7th element from a list
using enumerate function'''
# list1 = [1,2,3,4,5,6,7]
# for idx,item in enumerate(list1):
#     if(idx==2 or idx==4 or idx==6):
#         print(item)

'''write a comprehension list to print a list which contains the  multiplication
table of user entered numb'''
# a = int(input("Enter a number: "))
# lstm = [a*i for i in range(1,11) ]
# print(lstm)

'''write a program to display a/b where a and b are int if b =0  display infinite by 
handling the zerodivisionerror'''


# try:
#     a= int(input("Enter the 1st numb: "))
#     b= int(input("Enter the 2nd numb: "))
#     print(a/b)
# except ZeroDivisionError as v:
#     print("infinite")

''''store the multiplication tables genrated ina file name table.txt'''
a = int(input("Enter a number: "))
lstm = [a*i for i in range(1,11) ]
with open("table.txt","a") as f:
    f.write(f"Table of {a}: {str(lstm)} + \n") #table will be stored in file
    #here we have to convert the table list in string because in txt file
    #we can't store int

