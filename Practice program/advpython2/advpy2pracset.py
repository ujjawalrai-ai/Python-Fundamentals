'''practice set advance python 2'''
'''Q1 - create 2 virtual environments, install few pacakges inn the  first one
how do you create a similar environment in the second one?'''
#first question is done see it in folder of harrypythonseries

'''write a program to input name,marks and phone no.
of a student and format it using the format function like below'''
# name = input("Enter name: ")
# marks = input("Enter his marks: ")
# pno = input("Enter his phone number: ")
# a ="The name of the student is {},his marks are {} and phone numebr is {}".format(name,marks,pno)
# print(a) 
#solved question no.2 if we don't specify the index then also it will
#get format the new value will be placed index wise as we have entered in format bracket

'''a list contains the multiplication table of 7, write a program
to convert it to vertical string of same numbers'''
# table = [str(7*i )for i in range(1,11)] #Here converting the table in string
# # print(table)

# s =".\n".join(table) #here we joined next line using join funct
# print(s)

#or we can also do it in this way
# table = [str(7*i) for i in range(1,11)] #here we have to change the data type to str
# for i in table:
#     print(i,end =".\n")#prints the table in vertical order
# print(type(i))  #to check whether the output is in str or not

'''p-4 =filter a list of no. divisible by 5'''
# lst1 =list(range(1,31)) #adding number in list
# def divisible5(num):
        
#         if(num%5==0):
#            return True
#         return False
# divi5 =filter(divisible5,lst1)
# print(list(divi5))

'''p-5 = find the maximum if the numbers in a list
using the reduce funct'''
# from functools import reduce
# lst1 = [9,24,86,5,3,2,1]
# def max(a,b):
#     if(a>=b):
#         return a
#     return b
# maxNo = print(reduce(max,lst1)) #reduce takes argument funct and list
'''p-6 = run pip freeze for the system interpreter. Take the content
and create a virtualenv

Ans- we have created a similar virtualenv named as mukeshenv  in which we have
installed numpy library'''
'''p-7 =explore the "Flask"module and create a web server using Flask and Python
we pip install flask
then we go on flask module site on google copy the 
code of minimal  application and run it'''
from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"
app.run() #here the output will give a basic web server which shows hello world

#completed