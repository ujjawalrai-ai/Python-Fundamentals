'''solving practice set of harry of oops '''
# class Programmer:
#     company ="Microsoft"
#     def __init__(self,name,post,salary):
#         self.name = name
#         self.post = post
#         self.salary =salary

# p =Programmer("Alok","SDE",35000)
# print(p.name,p.post,p.salary,p.company)

'''p-2--> make a class calculator that is  capable of of doing
of finding sq,cube and square root of a numb.'''
# class Calculator:
#     def __init__(self,n):
#         self.n = n

#     def square(self):#in every funct self argument is necessary
#           print(f"The square is: {self.n*self.n}")
#     def Cube(self):
#          print(f"The cube is: {self.n*self.n*self.n}")

#     def SquareRoot(self):
#          print(f"The square root is: {self.n**1/2}")
# a =Calculator(4) #creating obj with class name
# a.square()
# a.Cube()
# a.SquareRoot()

'''create a class attribute a; create an obj from it and set 'a'
directly using obj.a =0. does this change the class attribute'''
# class Demo:
#  a =4
# o = Demo() #creating an obj or instance
# print(o.a) #prints the class attributes because instance attribute is not present
# o.a =0 #instance attribute is set
# print(o.a)#prints the instance attribute because instance attribute is present
# print(Demo.a) #prints the class attribute which doesn't change

'''use static method in prob-2 to greet user with hello'''
# class Calculator:
#     @staticmethod
#     def greet():
#          print("Hello Sir!!")
         
#     def __init__(self,n):
#         self.n = n

#     def square(self):#in every funct self argument is necessary
#           print(f"The square is: {self.n*self.n}")
#     def Cube(self):
#          print(f"The cube is: {self.n*self.n*self.n}")

#     def SquareRoot(self):
#          print(f"The square root is: {self.n**1/2}")
# a =Calculator(4) #creating obj with class name
# a.greet() #calling static method
# a.square()
# a.Cube()
# a.SquareRoot()

'''create a class train which has method book ticket ,get status(no. of seats)
and get fare info of train'''
import random 

# class Train:
#     def __init__(self,trainNo): #here we intoduced a construct so we don't need
#         #need to write it as argument in the method
#         self.trainNo = trainNo
#     def book(self,fro,to):
#         print(f"TIcket is booked in train no. {self.trainNo} from {fro} to {to}")
#     def getstatus(self):
#         print(f"Train no: {self.trainNo} is running on time")
#     def getFare(self,fro,to):
#         print(f"Ticket fare in train no: {self.trainNo} from {fro} to {to} is {random.randint(200,1000)}")

# t = Train(12143)
# t.book("Rampur", "Delhi")
# t.getFare("Rampur", "Delhi")
# t.getstatus()

'''can we write anything else on the place of self parameter like slf or harry does this cause any effect'''
class Train:
    def __init__(harry,trainNo): #whatever parameter we write 
        harry.trainNo = trainNo #cause no effect on output
    def book(self,fro,to):
        print(f"TIcket is booked in train no. {self.trainNo} from {fro} to {to}")
    def getstatus(self):
        print(f"Train no: {self.trainNo} is running on time")
    def getFare(self,fro,to):
        print(f"Ticket fare in train no: {self.trainNo} from {fro} to {to} is {random.randint(200,1000)}")

t = Train(12143)
t.book("Rampur", "Delhi")
t.getFare("Rampur", "Delhi")
t.getstatus()