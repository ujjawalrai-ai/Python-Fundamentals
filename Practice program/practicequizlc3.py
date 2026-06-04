#first quiz  to store this word meaning in a dictionary
# dict1 = {
#     "table":["a piece of furniture","list of facts and figures"],
#          "cat": "a small animal"
# }
# print(dict1)

'''ques 2
you are a given a list  of subjects for students
assume one classroom required dor 1 subject
how many classrooms are needed by all students'''
#solution
# subj = {"python","java","c++","python","javascript",'java',"python",
#         "java","c++","c"}
#  #classroom needed 
# print("total class required ",len(subj))

'''ques 3'''
# marks = {}
# x = int(input("marks of phy: "))
# marks.update({"phy" :x})
# y = int(input("marks of chem: "))
# marks.update({"chem" : y})
# z  = int(input("marks of maths: "))
# marks.update({"maths": z})
# print(marks)
'''ques 4- to store 9 and 9.0  separe values in the
set (you can take help of buil in data types)'''
set1 = {9,9.0} #without built in data types
# print(set1) #print only 1 value 9
#1st method
set2 = {9,"9.0"}#with the help of str
#2nd method
set2 = {("int",9),
        ("float",9.0)} #or in form of pairs stored in tuples
print(set2)