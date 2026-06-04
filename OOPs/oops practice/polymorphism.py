import math
class Shape:
    def area(self):
        return 0
class Circle(Shape):
    def __init__(self,radius):
        self.radius =radius
    def area(self): #self parameter is necessary in during method declaration
        # return 3.14*self.radius**2
        #can also be write as (rounding off pie value till 2 digit)
        return round(math.pi,2)*self.radius**2
class Rectangle(Shape):
    def __init__(self,len,breadth): 
        self.len =len
        self.breadth =breadth
    def area(self): #overriding area method
        return self.len*self.breadth

# c =Circle(4)
# r =Rectangle(3,4)
# print(c.area())
# print(r.area())

#real polymorphism used interview level
Shapes =[Circle(3),Rectangle(3,4)]
for shape in Shapes:
    print(shape.area())