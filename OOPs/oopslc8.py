# class Student:
#     name = "karan"
# s1 = Student() #creating obj
# print(s1.name) #print the name in the class 
# print(s1) #returns the type of the s1 -> obj
# s2 = Student()
# print(s2.name) #return the same name as in the class only that name is defined

'''creating a class as  factory for cars'''
# class Cars: #creating class
#     color = "red"
#     brand = "buggati"
# car1 = Cars() #obj creation
# print(car1.color)
# print(car1.brand)

'''writing the  constructor or init funct.'''

# class Student:
#     def __init__(self): #constructor always takes param
#         #it's first param should be self that refers to the obj created
#         print(self) #it will be same as the s1
#         print("Adding new students") #output 
#         #because the constructor will get invoked by itself
     
# s1 = Student() #here as the obj is created the it will
#automatically call the init or construct.

#we can also take multiple param in const.
# class Student():
    
#     def __init__(self,fullname):
#         self.name = fullname #here self.name will create a variable 
#         #and the value of full name get allot to that variable
#         print("Adding new students")

# s1=Student("Karan") #any value we pass here will get in fullname
# #here the construct gets called so it will make it to print 
# #adding new students data
# print(s1.name) #karan 

# s2 = Student("arjun") #here again constructor get called so value under it gets printed
# print(s2.name)        

'''we can also make a class and pass name with marks
as parameter'''
# class Student:
#     def __init__(self,name,marks):
#         self.name = name #fullname can be also write as name
#         self.marks = marks
       # print("Adding new students")
# s1 = Student("karan",93)
# print(s1.name,s1.marks)
# s2 = Student("arjun",90)
# print(s1.name,s2.marks) #name with marks gets printed

'''constructor type'''
#default const.
# def __init__(self): #inwhich only self parameter is passed
#     pass
# #parametrized const.
# def __init__(self,name,marks): #includes other param also
#     print("Adding new students")
#in above only param. constr. execute because in the obj the param we 
#passed is matching with param. costr. that's why the default constructor won't be execute

'''class and instance attributes'''
# class Student:
#     #decalring two class attributes
#     college_name = "ABC College"
#     name = "anonymous" #class attributes ->commo for all obj
#     def __init__(self,name,marks):
#         self.name = name #obj attr >class attri
#         self.marks = marks
#         print("Adding new student in Database..")

# s1 = Student("Karan",97) #obj attr is name of student
# print(s1.name) #here it will print the name of students not annonymous
# #because the preference for obj  att> class attr when the obj and class atri have same name
# print(Student.college_name) #to access class attr
#in genreal case we don't allot same name to class and obj atrib

'''methods '''
# def method_name(self):   in methods we always pass self param
# #whether we are using it or not
# #print(" fdsffodff",self.name)
# #to execute it ---- obj_name.method_name()

# class Student:
#     def welcome(self):
#            print("welcome student,",self.name) #welcome student and name
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks
#     def get_marks(self): #defining method for showing the marks
#      return self.marks

# s1 = Student("mukesh",97)
# s1.welcome()
# print(s1.get_marks())  #we can define different method and 
#use them in diff way

'''practice quiz'''
# class Student:
#     def __init__(self,name,marks):   #here we define the marks in list method e.g [43,54,67]
#         self.name = name             #we can also define it separately
#         self.marks = marks
#     def average(self):   #in module we pass self param always
#         sum = 0
#         for val in self.marks: #running loop for sum as marks is stored in variable formed by sel.marks
#             sum+=val
#         avg = sum/3
#         print("hi",self.name,"your average score is: ",avg)

# s1 = Student("Siddarth ",[88,98,101])
# s1.average()
# #if we have to change the value of our name attribute  
# s1.name="Mukesh dalal" #changing the name
# s1.average()

'''static methods'''
#this methods don't use self param..
class College:
    def __init__(self,college_name):
        self.college_name = college_name
        

    @staticmethod #decorator
    def name_clg(): #SElf pararm. is not passed and static method is used
        print("my college is ABC college")

c1 = College("abc college")
c1.name_clg() #here output 0f method will be printed
