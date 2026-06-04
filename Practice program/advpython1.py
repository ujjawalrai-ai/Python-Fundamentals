'''walrus operator(:=)  -> alllows you to assign values to variables as part of expression'''
# if(n:= len([1,2,4,5,6]))>3:
    # print(f"List is too long ({n} elements,expected <=3)")
    #output : list is too long(5 elements ,ecpected <=3)

'''types definition = are added using colon(:) syntax for variables
and -> synatax for funct return types'''
# n: int = 5 #here we declare the type as int of n
# #n. now when we perform this we get all methods for n
# name:str = "Akash" #added the type string
# #it is helpful when defining funct to easily understand funct return types
# def sum(a:int,b:int) ->int:
#     return (a+b) #will perform int add operation
'''adv type hints = python's typing module provides more advance modules'''
#syntax
# from typing import List,Tuple,Dict,Union
# #list of integers
# numb: List[int] =[1,2,3,4] 
# #Tuple of a string and int
# person: Tuple[str,int] = ("Alice",30)
# #dict of string keys and innt values
# score:dict[str,int]= ("alice":89,"bob":54)
# #union types for variables that can hold multiple  types
# identifier: Union[int,str] ="ID123"
# identifier = 1213 #also valid

#allow us to understand the data structures used at a glance

'''match case statement = similar to switch case statement
the syntax involves matching a variable agains several cases using case keyword'''
# def http_status(status):
#     match status:
#         case 200:
#             return "Fine"
#         case 404:
#             return "Not found"
#         case 500:
#             return "Internal server error"
#         case _:
#             return "unknown status" #default case
        
# print(http_status(200))
# print(http_status(404))
# print(http_status(500))
# print(http_status(700))#default case will execute
'''dict merge and update operators = new opertors | and |= allow
for merging and updating dict'''
# dict1 = {"Alice":90,"bob": 43}
# dict2= {"bob":54,"selmon":45}
# merged = dict1 |dict2
# print(merged) #output: {"alice":90,"bob":54,"selmon":45} value of bob gets updated 

'''now you can use multiple context managers in a single with statement
more cleanly using paranthesised context manager'''
# with (
#     open("file1.txt")as f1,
#     open("file2.txt")as f2
# ):
    #process the files

'''exception handling -> exception in python is handled using a try statement
and the  code that handles the exception is written in except clause'''
# divide = 7/0
# print(divide) #program gets crash and shows the error
#print("done") #won't get print as program get's crash in upper step
# try:
#     division = 7/0#might show error
#     print(division) #if get's divided so ok it prints the result 
# except Exception as e: #if not get divided than shows the exception but program won't be crash
#     print(e)#shows the  error without crashing the program
#     print("Thank you")  #will get execute as program is not crash it shows error only

'''specifying some exceptions e.g
except ValueError as v #when there is value error
except ZeroDivisionError #for zerodivision error
except TypeError
except: #for default cases'''
# try:
#     a = int(input("Enter the number: "))
#     print(a)
# except ValueError as v: #here we have a valueerror so this block get's executed
#     print("Error") #first it will get execute
#     print(v) #than the error will show  but program won't be  crash
# except Exception as e:
#     print(e)  #anyother exception will execute here

# print("Thank you")

'''for raising an exception'''
# a = int(input("Enter the number: "))
# b = int(input("Enter the 2nd number: "))
# #print(a/b) zerodivision error came but we don't want this error to  came
# if(b==0):
#     raise ZeroDivisionError("Our program is not meant to divide no. by 0") 
# else:
#     print(f"The division a/b is {a/b}")
    #here in raise the program will get crash because sommetime it has to crash for
    #fixing it when user knows  he had did the critical mistake so that he will fix it

'''Try with else cause :- sometimes we want to  run a piece of code when try
was succesful'''
# try:
#     a=  5/3  #here try block will run succesfully
#     print(a)
# except Exception as e:
#     print(e)
# else: 
#     print("I'm inside else") #hence this will run only when try block run successfully otherwise
    #it won't be run if try block has exception

'''try with finally :- python offers a finally clause which ensures execution of a piece of code inspective
of the exception
matlab finally code chalega humesa chahe error aye ya na aye  chaahe funct return  ho jye
ya chaale  finally chlega'''
# try: 
#     # a = 5/6
#     b = 5/0
#     # print(a)
#     print(b)

# except Exception as e:
#     print(e)

# finally:
#     print("i'm inside finally") #it will  run for a as well as b
    #we know b has zero division error

#but if we write the statement in this  way it will also run whether the run or get crash
# print("i'm inside finally")
 #the real use of finally came in funct
# def main():
#  try:

#     a = 5/6
#     # b = 5/0
#     print(a)
#     # print(b)
#     return #we know  in funct when  we return to uske  niche ka code nhi chalta
#  #but yaha  finally run hoga return k case me v
#  except Exception as e:
#     print(e)
#     return 
#  finally:print("i'm inside finally") #it runs in all cases

# main() #calling the funct 

'''for __name__ funt see the file module and main'''

'''global keyword ->is used to modify the variable outside of the current scope or funct.'''
# a =0 #global variable
# def fun():
#     #if we write global here value of a changes to 3
#     global a
#     a = 3
#     print(a)
    
# fun() #prints 3 - without global var
# #after global variable it prints 3
# print(a)  #prints 0 - without global variable ye bahar wla value hi lega
#after global variable prints #3

'''enumerate funct -> adds counter to an iterable and returns it'''
# list1 = [2,3,4,56,5,1]
 # idx =0
# for item in list1:
 #     print(f"The item numb at index {idx} is {item}")
 #     idx+=1

# #this can be simplified using enumerate funct

# for idx,item in enumerate(list1):
#         print(f"The item numb at index {idx} is {item}")

'''list comprehensions ->  is an elegant way to create lists based on existing lists.'''
mylist = [1,2,3,4,5]
# squaredList =[]
# for item in mylist:
#     squaredList.append(item*item)

# print(squaredList) #create a squared list of elemen of mylist

#doing the same method using list  comprehension
squaredList = [i*i for i in mylist]
print(squaredList) #same result we'll get