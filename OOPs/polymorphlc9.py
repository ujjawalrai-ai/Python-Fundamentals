'''polymorphism: operator overload'''
# print(2+4) #3 meaning of + = sum
# print("ujjawal" + "rai") #concatenate
# print([1,3,4] + [4,5,2]) #merging the list
#here in all three + oper has diff form of operation 

#taking e.g. of complex numb as there's no auch class
#in python for complex no. so we will create it
# class Complex:
#     def __init__(self,real,img):
#         self.real = real
#         self.img = img
#     def showNum(self): //have to pass 'self' in every functiom as argument 
#         print(self.real,"i + ",self.img,"j")

#     #defining normal function for adding complex no.
#     def __add__(self,num2):
#         realNew = self.real +num2.real
#         newImg = self.img + num2.img
#         return Complex(realNew,newImg)
#     def __sub__(self,num2):
#         realNew = self.real - num2.real
#         newImg = self.img - num2.img
#         return Complex(realNew,newImg)


# num1 = Complex(4,8)
# num1.showNum()

# num2 = Complex(3,1)
# num2.showNum()

# # #for adding two complex number
# # num3 = num1.add(num2)
# # num3.showNum() #calling funct to show the cmplx num

# #here if we want to add two complex no. with + opp we get error
# # num3 = num1+num2 #error 
# #so for solving this we make the add funct as dunder funct(__)
# num3 = num1+num2 #sum will be calc  
# num3.showNum() 
# #similarly  for subtract
# num4 = num1 - num2
# num4.showNum()

'''practice question '''
# 
# class Circle:
#     def __init__(self,r):
#         self.r = r
#     def Area(self):
#         area = (22/7)*self.r**2
#         print(area)
#     def Perimeter(self):
#         perimeter = 2*(22/7)*self.r
#         print(perimeter)

# c1 = Circle(4)
# c1.Area()
# c1.Perimeter()
# c2 = Circle(1)
# c2.Area()
# c2.Perimeter()

#solution 2 
# class Employee:
#     def __init__(self,role,department,salary):
#         self.role = role
#         self.department = department
#         self.salary = salary

#     def showDetails(self):
#         print("Role of employee: ",self.role)
#         print("Department of the employee is: ",self.department)
#         print("salary of the employee is: ",self.salary)


# #solution 3
# class Engineer(Employee):
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#         super().__init__("Engineer","IT","70k") #accessing const of parent class
# #here we are passing the role depart . and salary of engineer whose 
# #name we will search to find his role  and all
# eng1 = Engineer("alok dalla",24)
# eng1.showDetails()

#solution 4
class Order:
    def __init__(self,items,price):
        self.items = items
        self.price = price
    def __gt__(self,order2):
        return self.price > order2.price

order1 = Order("chips",5)
order2 = Order("drugs",500)
print(order1 > order2) #false this result is based on the price
#but if we remove the dunder funct
#we would get error






    