'''del keyword'''
#deleting obj prop or obj
# class clg:
#     def __init__(self,name):
#         self.name= name

# s1 = clg("Aloknath singh")
# print(s1.name) #name gets printed
# del s1.name #here the attribute  name has got deleted
# print(s1.name) #error come for this 

'''private(like) attributes and methods'''
# class Account:
#     def __init__(self,acc_No,acc_pass):
#         self.acc_No = acc_No
#         # self.acc_pass = acc_pass #public
#         self.__acc_pass = acc_pass  #making it private with 2 underscore(__)

#     def reset_pass(self): #creating a funct that can access the private memb.
#         print(self.__acc_pass)

# acc1 = Account("123334","abcde")
# # print(acc1.acc_pass) #abcde
# print(acc1.acc_No) #1223334
# # print(acc1.__acc_pass) #error as we make it private hence we can't acces it from outside the 
# #class but we can access it from inside the class
# acc1.reset_pass() # abcde as we can access it from inside the class

#example 2
# class Person:
#     __name = "Mukesh" #private mem

#     def __hello(self): #private(__)
#         print("hello person!!")

#     def welcome(self): #it access private mem from inside the class
#         self.__hello()

# p1 = Person()
# print(p1.__name) #error -> private mem
# print(p1.__hello()) #error bcoz private memb
# print(p1.welcome()) #hello person!!

'''inheritance '''
# class Rectangle:
#     def __init__(self,length,breadth):
#         self.len = length
#         self.bread = breadth

#     def area(self):
#         area = self.len * self.bread
#         print("area of the rect is: ",area)

# class Rectangle2(Rectangle):  #inheritance
#     def __init__(self, length, breadth):
#         self.len = length
#         self.bread = breadth  #here we have only allot the value but didn't define area funct

# rect1 = Rectangle2(2,4) #here error won't come as we have define inheritance so all the meth
# rect2 = Rectangle2(4,5) #are also available for child class also
# print(rect1.area()) #area  = 8

#another exampl
# class Car:
#     color  = "black" #defining color
#     @staticmethod #as we are not creating any obj so static method is used
#     def start():
#         print("car started..")
#     @staticmethod
#     def stop():
#         print("car stopped..")

# class Toyotacar(Car): #using inheritance to derived the prop from parent class
#     def __init__(self,name): #here we haven't define any method but still error wont come
#         self.name = name

# car1 = Toyotacar("fortuner")
# car2 = Toyotacar("prius")
# car1.start() #error wont come as prop of Car class is derived in child class
# car2.stop()
# print(car1.color) #black this prop also get printed

'''inheritance types'''
#single or single level inheritance
#previous example of car was it's e.g as it has one parent and one child class

'''multi-level inheritance'''
# class Car:
#     @staticmethod 
#     def start():
#         print("car started..")
#     @staticmethod
#     def stop():
#         print("car stopped..")

# class Toyotacar(Car): #using inheritance to derived the prop from parent class
#     def __init__(self,brand): 
#         self.brand = brand

# class Fortuner(Toyotacar): #it has prop of upper both classes
#     def __init__(self, type): #type means diesel or petrol or ev
#         self.type = type  #here it won't contain any method of start but as it derived the prop
        
# car1 = Fortuner("Diesel")
# car1.start() #here  we will get the output

'''multiple inheritance'''
#deriving prop form multiple base class to derived class
# class A:
#     varA = "welcome to class A"
# class B:

#     varB="welcome to class B"
# class C(A,B):  #inheriting prop of both base class
#     varC = "welcome to class C"

# c1 = C()
# print(c1.varA) #we get the output
# print(c1.varB)
# print(c1.varC)

'''super() method'''
# class Car:
#     def __init__(self,type):
#         self.type = type
#     @staticmethod
#     def start():
#         print("Car started ...")

#     @staticmethod
#     def stop():
#         print("car stopped..")

# class ToyotaCar(Car):
#     def __init__(self, name,type):
#         self.name = name
#         #self.type = type #here if we write this var type create inside derv class
#         #class but we want type from parent class
#         #here we use super method to access method of parent class
#         super().__init__(type) #method of parent class is called
#         #here in superclass constructor gets called and type value is passed in it that is electric
#         super().start() #here the start method of superclass get's called

# Car1 = ToyotaCar("prius","electric")
# print(Car1.type) #error come as in deriv class not such obj is there(without using super meth)

'''class method'''
#Used to access and change the class attributes 
# class Person:
#     name = "annonymous" #class attributes that we want to change
#     def changeName(self,name): #def obj method for changing the class attribute
#         self.name = name #here it does not change the attribute it create new name inside obj

# p1 = Person()
# p1.changeName("Siddharth")
# print(p1.name) #siddarth
# print(Person.name) #annonymous here class attribute hasn't changed 

#changing or modifying the class attributes
#self.__class__.attribute or classname.attribute (1st method)
# class Person:
#     name = "annonymous"
#     # def changeName(self,name):  #here  self is refering to obj
#     #     self.__class__.name = name #or we can write the new name that we want it to keep
#         #Person.name  = "siddarth" #here both are same
#         #2nd method through class method same operation
#     @classmethod #decorator take  the prescribed funct and directly changed the class attributes
#     def changeName(cls,name): #here cls is refering to class not self
#         cls.name  = name #modifying the name 

# p1 = Person()
# p1.changeName("bulbasaur")
# print(p1.name) #bulbasaur 
# print(Person.name) #bulbasaur   

'''property'''
#suppose we have to find percentage of the marks given and convert 
#the percentage into string
# class Student:
#     def __init__(self, phy, chem, math):
#         self.phy = phy
#         self.chem = chem
#         self.math = math
#         self.percentage = str((self.phy + self.chem + self.math)/3) + "%"

# stud1 = Student(90,98,97)
# # print(stud1.percentage) #calling the percentage 
# #suppose if the marks of phy is wrong real marks is 86
# stud1.phy = 86 #correcting the marks
# print(stud1.phy) #updated marks
# #now we want the percentage with the updated marks
# print(stud1.percentage) #here the marks in percentage will not be 
#updated it is calculated with val of old marks
        
#to calculate the updated percentage with corrected marks    
# class Student:
#     def __init__(self, phy, chem, math):
#         self.phy = phy
#         self.chem = chem
#         self.math = math
#         # self.percentage = str((self.phy + self.chem + self.math)/3) + "%"
#     # def calcPercent(self):
#     #     self.percentage = str((self.phy + self.chem + self.math)/3) + "%"
#     #other method to do the same is via property
#     #when attribute value depends on function so we make that funct. to property
    

# stud1 = Student(90,98,97)    
# #print(stud1.percentage) #percentage with wrong marks
# stud1.phy = 86 #correcting the right marks first
# stud1.calcPercent() # then calling calcpercentage to calclulate percdentage
# print(stud1.percentage) #percentage value changed 93.67%

#these thing can also be done using property decorator
class Student:
    def __init__(self, phy, chem, math):
        self.phy = phy
        self.chem = chem
        self.math = math

    @property
    def percentage(self):
        return str((self.phy + self.chem + self.math)/3) + "%"
#here whatever value will be returned gets converted to property 
stud1 = Student(90,98,97)
stud1.phy = 86
# stud1.calcPercent() here we don't have to call any extra method
# print(stud1.percentage)
print(stud1.percentage) #ans
#as we changed or update the marks the percentage gets updated