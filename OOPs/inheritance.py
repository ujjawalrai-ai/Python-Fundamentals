'''p-1 class two represent 2d vector and inherit it's prop to 3d vector class'''
# class TwoDVect:
#     def __init__(self,i,j):
#         self.i = i
#         self.j = j
#     def show(self):
#             print(f"The vector is {self.i}i +{self.j}j")
# class ThreeDVect(TwoDVect):
#     def __init__(self, i, j,k):
#         super().__init__(i,j) #super funct will call the method of base class
#         self.k = k
#     def show(self):
#             print(f"The vector is {self.i}i +{self.j}j +{self.k}k")

# d=ThreeDVect(2,3,4)
# c=TwoDVect(4,3)
# c.show()
# d.show()

'''p-2=create class pets from a class animals and further creates a class dog
 from pets and add a method bark to class dog'''
# class Animals:
#     pass

# class Pets(Animals):
#     pass
# class Dog(Pets):
#     @staticmethod
#     def Bark():
#         print(f"Dog is barking!!")
# d = Dog()
# d.Bark()

'''p-3 = create a class employee and add salary and increment prop to it'''
# class Employee:
#     salary = 234
#     increment = 40
#     @property
#     def Salaryincrement(self): #we  made this  property so that we can get the increment
#         return self.salary+self.salary*(self.increment/100) #changing this formula 
#     #to  increment formula taking self.salary common and transfering variables
#     @Salaryincrement.setter #here it changes the increment property
#     def Salaryincrement(self,salary): #here if we give salary after increment it changes it to the increment amount
#         self.increment =((salary/self.salary)-1)*100
    
# emp1 =Employee()
# #print(emp1.Salaryincrement) #it prints salary after increment
# emp1.Salaryincrement =300
# print(emp1.increment) #print the percentage of increment
'''p-4 = make a class Complex to represent compleex numbers  along  with overloaded
operators + and * which  adds and multiplies them'''
# class Complex:
#     def __init__(self,real,imag):
#         self.real =real
#         self.imag =imag
#     def showNumbers(self):
#         print(f"{self.real} + {self.imag}i")

#     def __add__(self,c2): #overloading the operator
#         return Complex(self.real+c2.real,self.imag+c2.imag)
#     def __str__(self): #for changing the output to complex type
#         return f"{self.real} +{self.imag}i"
#     def __mul__(self,c2):
#         return Complex((self.real*c2.real -self.imag*c2.imag),(self.real*c2.imag+ self.imag*c2.real))
        
#     # def __str__(self):
#     #     return f"{self.real}+{self.imag}i"

# c1 = Complex(4,3)
# c2 = Complex(2,5)
# c1.showNumbers()
# print(c1+c2)
# print(c1*c2)

'''p-5&6 = make a  class vector reprsenting a vector of  n dimensions
overload the + and * operator which calculates the sum and dot product
p-6 write __str__() method to print the vector
p-7 -->override the __len__() method of vector to display the dimension'''
# class Vector:
#     def __init__(self , i, j, k):
#         self.i = i
#         self.j = j
#         self.k = k
#     def showVect(self):
#         print(f"{self.i}i +{self.j}j +{self.k}k")

#     def __add__(self,other):
#         return Vector(self.i+other.i,self.j+other.j,self.k+other.k)
#     def __str__(self):
#         return f"Vector({self.i}i +{self.j}j +{self.k}k)" #display the vector
#     def __mul__(self,other):
#         result = self.i*other.i + self.j*other.j + self.k*other.k
#         return result
#         # return self.i*other.i +\
#         #        self.j*other.j +\
#         #        self.k*other.k #here +\ operator sum these three products together to produce
#     #a single scalar value
#     def __len__(self):
#         return 3 #as vector length is max 3
    
# vect1 = Vector(2,3,4)
# vect2 = Vector(1,1,1)

# print(vect1+vect2)
# print(vect2*vect1)
# print(len(vect1))#dot product of both vectors

'''for another solution of p-7 if the len of vector is variable'''
class Vector:
    def __init__(self, l): #here l is list means if the len of vector is variable
        self.l = l

    def __len__(self):
        return len(self.l)  #returning the len of  the list
#testing the implementation
v1 = Vector([1,1,2,3]) #here passing the vector dimension in list
print(len(v1)) #4
#output is correct