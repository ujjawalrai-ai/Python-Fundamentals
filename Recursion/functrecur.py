'''practice set for function and recursion'''
#Q1 to conveert celcius to farhenheit
temp = int(input("Enter the temperature in °C: "))
def temptoF(temp):
    f1 = (temp*(9/5)+32)
    f = round(f1,2)
    return (f"temp in farenheit is: {f}")
print(temptoF(temp))

#function to prevent a print funct to print  new line
print("a",end = "") #end funct prevent it to print new line

'''to print first n lines in pattern
***
**
*   for n= 3'''
n =int(input("Enter the number n: " ))
def starFunct(n):
    if(n==0):
        return
    print("*"*n)
    starFunct(n-1 )#recursion
print(starFunct(n))

'''functionn to convert inches to cm'''
n = int(input("Enter the numb of inches: "))
def conTocm(n):
    if(n==0):
        return
    cm = n*2.54
    return cm
print(f"The corresponding value in cm is {conTocm(n)}")

'''write a funct to remove a given word from a list ad strip
it at the same time '''
#function to remove the particular word from the list
# l = ["Rohan","Harry","Shubham","an"]
# def removfunct(l,word):
#     for item in l:
#         return l.remove(word)
# print(removfunct(l,"an"))
# print(l)

# #for ad strip it at the same time in the list 
# def removfunct(l,word):
#     n = []
#     for item in l:
#         if not(item == word):
#             n.append(item.strip(word))
#             return n
        

# print(removfunct(l,"an"))