'''print numbers from 100 to 1'''
# for i in range(100,0,-1):
#     print(i)
#step size can be negative also if we want to reverse something
'''print mltiplication table of number n'''
# n = int(input("Enter the number: "))
# for i in range(1,11):
#     print(i*n)

'''pass statement'''
# for i in range(10):
#     #some code
# print("some useful work")    #here error will come as no code is written in for loop
# #to skip this error we can use pass 
# for i in range(5):
#     pass #we temporarily use pass and later we can complete this code
#if want to put some code
#we can also use pass with if 
# if(i>5):
#     pass
# print("some useful work")


'''practice ques'''
'''to find sum of n natural numb using while loop'''
#n = int(input("Enter the number n: "))
# sum= 0
# i = 1
# while i<=n:
    
#     sum +=i
#     i+=1
# print("total sum : ",sum)

#using for loop 
# sum = 0
# for i in range(1,n+1):
#     sum+=i
#     i+=1
# print("TOtal sum: ",sum)    

'''ques 2 write a program to find the factorial of first n numbers
using a for loop'''
# n = int(input("Enter the number: "))
# fact =1
# for i in range (1,n+1):
#    fact*=i
#    i+=1
    
# print("Factorial of the number is: ",fact)       

'''using a while loop'''
# fact =1
# i = 1
# while i<=n:
#     fact*=i
#     i+=1
# print("factorial of ",n,"is ",fact)    