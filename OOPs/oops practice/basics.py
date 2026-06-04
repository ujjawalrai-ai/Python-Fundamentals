'''basics oops application for a easy class student
to calculate avg using the method and have displayed the grade'''
class Student:
    
    def __init__(self,name,marks):
        self.name =name
        self.marks =marks
    def avg_calc(self):
        sum =0
        
        for i in self.marks:
            sum+=i
            avg =sum/(len(self.marks))
        return avg
    def display_grade(self):
        avg =self.avg_calc()
        if avg>=75:
            return ("A")
        elif avg>=50:
            return ("B")
        else:return ("C")

s1 =Student("raman",[40,56,78,30])
print(s1.avg_calc())
print(s1.display_grade())



        