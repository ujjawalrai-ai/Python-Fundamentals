'''virtual environment -> is same as interpreter but is isolated from the other
python environments on the system
virtual env - creates a copy of global python and then install the required libraries if we want  to work
on some lower version  of libraries
it means we can install diff version of pandas or anyother library in global python or  virtual environment
to  install virtual enviroment we have to write in terminal
pip install virtualenv -- it will install the virtual environment
then it will ask if whether you want to select it for this folder or not  so yes

to activate the virtual environment we have to write in powershell or terminal
.\env\Scripts\activate.ps1
it will show(env) in bracket it means it has been activated
so now whatever we install it will geet install in  virtual env
to deactivate it we will write- 'deactivate' then whatever we  will install
it will get install in global python'''


'''pip freeze command - returns all the packages installed in a given
python environment along with the version
have to write it in terminal 
if we want all the installed libraries to  save it in a txt file we will write
pip freeze > requirements.txt    here it will all geet stored in txt file name requirements

whenever hum python project par kam krte hai to
ye command chala ke requirement.txt file bana lete hai 
aur  pip install - r .\ requirements.txt  ye chala  ke  sare  pacakages us python environment me
install kar  lete hai'''

'''lambda function -- function creatd using 'lambda' keyword
syntax = lambda arguments:expressions'''
#can be used as a normal function
# def square(n):
#     return n*n

#writing it using lambda funct
# square = lambda x:x*x
# print(square(3))

#addition lambda funct
# add =lambda a,b,c:a+b+c
# print(add(1,2,3))

'''join method - works for string'''
# a = ["Harry","Rohan","shubham"] #if we want add these name with das(-)
# # final = "-".join(a)
# #if we want to add these string  with :: (colon)
# final ="::".join(a)
# print(final)

'''format method(strings -- formats the values inside the string into a desired output'''
# a = "{0} is a good {1}".format("harry","Boy") #1
# b = "{1} is a good {0}".format("harry","Boy") #2
# #here the num in curly braces shows 0 = 1st argument and 1 = second argument

# #output for 1
# print(a)
# #harry is a good boy
# #output for 2
# print(b)
#boy is a good harry
#used very less after we have f string func

'''map filter and reduce - map applies a funct to all the items in an input_list'''
#map example
list1 = [1,2,3,4]
# sq =lambda x:x*x
#here map takes first argument  as funct and 2nd argument as list
# sqlist = map(sq,list1) #to get the output in list we have to convert it in to the list
# print(list(sqlist)) #converting in list
#here this sqlist is iterable we can iterate on it using for loop

'''filter example - it takes 1st argument as funct and 2nd as list  '''
# def even(n):
#     if(n%2==0):
#         return True #if true loop will return from here 
#     return False
# onlyEven = filter(even,list1) #have to convert it in to the list
# print(list(onlyEven)) 

'''reduce example - we have to import the reduce funct from functools module'''
from functools import reduce
#reduce example
def sum(a,b): #funct
    return a+b
def multiply(a,b):
    return a*b
print(reduce(sum,list1)) #here the reduce funct run on the list ek ek kar k
#pehle 1 and 2 par then jo result ayega wo and 3 then the  result and 4 = 10

#for multiply
print(reduce(multiply,list1)) #24 in similar way multiply happens