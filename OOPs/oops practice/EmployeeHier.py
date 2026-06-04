'''here we have used inheritance and super() method
and used method override'''
class Employee:
    def __init__(self,name,salary):
        self.name =name
        self.salary =salary
    def total_salary(self): #in method self parameter is passed always
        return self.salary
class Manager(Employee):
    def __init__(self, name, salary,bonus):
        #here we have to introduce new variable hence we did this
        super().__init__(name,salary) #using super method to refer to the  parent class constructor
        self.bonus =bonus #new variable declarations
    def total_salary(self):
        return self.salary+self.bonus #hence here we can use the variable of parent class
class Developer(Employee):
    def __init__(self, name, salary,language):
        super().__init__(name,salary) #super method is used to refer the parent class variable 
        self.language=language
    def total_salary(self):
        return self.salary+5000 #fixed incentives
e1 =Employee("Raman", 25000)
m1 =Manager("amit",10000,4500)
d1 =Developer("sunita",12000,"python")
print(e1.total_salary()) #25000
print(m1.total_salary()) #14500
print(d1.total_salary()) #17000
        
    