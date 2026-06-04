'''without funct 
with redundancy(repeat)'''
# a= 4
# b=5
# sum = a+b
# print(sum)
# #more lines of code
# a=8
# b=4
# sum= a+b
# print(sum)
#  #more lines of code 
# a =12
# b=14
# sum = a+b
# print (sum) #here the redundancy in code or the repeatability is a sign of bad programmer
'''without funct'''
# def sum(a,b):   #here we define a funct and the redundancy has decreased 
#  #and same task has performed
#  s =a+b
#  print(s)
#  return (s)

# sum(4,5)
# sum(25,54)
# sum(2,9)

'''functions'''
# def calc_sum(a,b):  #funct definition
#     #def funct_name(parameters1,parameters2)
#     return calc_sum
# sum = calc_sum(4,3)  #function call
# #funct_name(argument1,argument2)
# print (sum)

'''function with no parameters and no return value'''
# def print_hello():
#     print("hello")
# output =print_hello()    #return none as funct returns no value hence
# #in the output of that funct we get none value
# print(output) #"None" value we get

'''average of 3 numbers'''
# def calc_avg(a,b,c):   #define the function
#     sum = a+b+c   #we can also use loops and all in the funct
#     avg = sum/3
#     return avg
#  #taking parameters 
# avg = calc_avg(4,5,6)
# print(avg)

'''funct types
built in funct'''
# print("Ujjawal","Siddarth") #seperator = " "
# print("Ujjawal")
# print("Siddarth")  #end = /n next line 
#to print it in same line you have to pass ending parameter value 
# print("Ujjawal",end = " ") #here we pass ending parameter value = " " space
# print("Siddarth") 
'''user defined funct'''
#default parameter
# def cal_prod(a,b):
# def cal_prod(a=2,b=4):

#     print(a*b)
#     return a*b
# cal_prod(1) #return error as 2 argument has been defined inside it
# cal_prod() #return the value 8 as value of a and b has passed in funct
#so if we won't pass any argument when we call it still it gives value

# default parameter
# def cal_prod(a,b=4): #here we have defined value of b

#     print(a*b)
#     return a*b
# cal_prod(1) #here we have pass one argument only so this value get passes to 'a'

'''note- default value should always come before the normal value like in above
a is default value and b is non default value'''
# def cal_prod(a=3,b):
#     print(a*b)
#     return a*b
# cal_prod(1) #shows error because non default parm should always come after default param
#if we have to put value of a = 3 then it should come after b
def cal_prod(b,a=3):
    print(a*b)
    return a*b
cal_prod(1) #output = 3