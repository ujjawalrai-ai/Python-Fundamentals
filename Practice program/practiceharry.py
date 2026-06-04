#function and recursion 
#function to find greatest number
# n1 = int(input("Enter the first number: "))
# n2 = int(input("Enter the second number: "))
# n3 = int(input("Enter the third number: "))
# def maxNo(n1,n2,n3):

#     if(n3>=n2 &n3>=n1):{
        
#             print(n1," is greatest")
#         }
#     elif n2>=n1&n2>=n3:
#      print(n2, " is greatest")


#     else: print(n3 ," is greatest")

# print(maxNo(5,3,7))


'''for finding percentage'''

# s1 = int(input("Enter the number of 1st subj: "))
# s2 = int(input("Enter the number of 2nd subj: "))
# s3 = int(input("Enter the number of 3rd subj: "))
   

# def TotalPercentage(s1,s2,s3):
#         sum = s1+s2+s3
#         percent = (sum/300)*100
#         rounded_off = round(percent,2)
#         return rounded_off

# calcPercent = TotalPercentage(s1,s2,s3)
    

# if(calcPercent>=40 and s1>33 and s2>33 and s3>33):
#      print("you're passed",calcPercent)

# else:print("you're failed,try again next year")

'''to detect spam msg keywords'''
# m1 = "Make a lot of money"
# m2 = "buy now"
# m3 = "subscribe this"
# m4 = "click this"
# message = input ("Enter your comment: ")
# if(m1 in message or m2 in message or m3 in message or m4 in message):
#     print("The comment is spam: ")
# else: print("this comment is not a spam")

'''to find the input character contains 10 chr'''
# username = input("Enter the username: ")

# if(len(username)==10):
#         print("The username has 10 charcter")
# elif(len(username)>10):print("The username has greater than 10  charcters")
# else:print("it has character less than 10")

'''to check whether the  list  contain the name or  not'''
# lst = ["Harry","shubham","rohan","divya"]
# name = input("Enter your name: ")

# if(name in lst):
#         print("The list contain the entered name")
# else:print("List doesn't contain the entered name")

'''to mark the grade of  the student based on their marks'''
# marks = int(input("Enter your marks: "))
# if(90<marks<=100):
#     grade = "Ex"
# elif(80<marks<=90):
#           grade = "A"
# elif(70<marks<=80):
#           grade = "B"

# elif(60<marks<=70):
#           grade = "C"

# elif(50<marks<=60):
#           grade = "D"

# elif(marks<50):
#           grade = "F"

# print("Your grade is: ",grade)

'''to checck whether a given post is talkinng about harry'''
# post = input("enter the post: ")
# #if("Tausif" in post): #here if the post contain tausif in lower case then it still shows the 
#     #post doesn't contain it so for that we can write
# if("Tausif".lower() in post.lower()): #here it changed it in lower case and the post also then try to find it
#     print("The post is talking about tausif")
# else:print("the post doesn't talk about tausif")

'''loops in python'''
# l = [1,"harry",False,"shubh","This","Rohan","shubham"]
# i = 0
# while(i<len(l)):
#     print(l[i])
#     i+=1

#for loop with else 
# lst1 = (1,3.23,"samay","meera",3) #for loop inn tuples
# for i in lst1:
#     print(i)
# else:print("All elements are printed") #this get's executed when the loop ends or condition is not met

'''practice set of loops '''
# n =int(input("Enter thee number: "))
# for i in range(1,11):
#     print(f"{n} X {i} = {n*i}")
#     i+=1

'''write a program to greet person whose name starts with S in the list'''
# lst = ["Harry","Soham","Sachin","Rahul"]
# for  i in lst:
#     if(i.startswith("S")):
#         print(f"Hello {i}")

'''sum of first n natural numb'''
# n = int(input("Enter the number: "))
# i= 1
# while(i<=n):
#     sum = (n*(n+1))/2
#     print(f"sum of first {n} natural numb is: {sum}")
#     break

'''printing the star pattern
  * here 2 indent spaces are there
 *** here 1 indent spaces are there
*****
 for n = 3'''
# n = int(input("Enter the number: "))
# for i in range(1, n+1):
#     print(" "*(n-i),end ="") #here how do we know n-i space we want so  it came from practice
#     print("*"*(2*i-1),end="")
    
#     print("") #here print by default new line add  kr dega
'''another star pattern
*
**
***
for n =3'''
# n = int(input("Enter the number: "))
# for i in range(1, n+1):
#     print(" "*0,end ="")
#     print("*"*i,end="")
#     print("")
'''for star pattern for n= 3
***
* *
***'''
# n = int(input("Enter the number: "))
# for i in range(1,n+1):
#     if(i==1 or i==n):
#             print("*"*n,end ="")
#     else:
#          print("*",end ="")
#          print(" "*(n-2),end ="")
#          print("*",end="")
#     print("") #newline after completing 1 iteration
'''print table of n using for loop in reverse order'''
# n = int(input("Enter number n: "))
# for i in range(1,11):
#     print(f"{n} X {11-i} = {n*(11-i)}")
#     i+=1
