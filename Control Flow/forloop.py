'''for loop use'''
# num =[1,2,3,4,5]
# for val in num:
#     print(val)   #to print the value in the list
# veggies = ["potato","brinjal","ladyfinger","cucumber"]
# for veggie in veggies:
#     print(veggie)
    #we can also use for loop on tuples
# tup = (1,2,3,4,5)
# for i in tup:
#     print(i)

'''for loop use in strings'''
# str = "Ujjawal"
# for char in str:
#     print(char)

'''for loop with else'''
#for el in list:
#some work
#else: 
#work when the loop ends

# str = "Ujjawal"
# for char in str:
#     print(char)
# #else: print("End")  we can also print it by this
# print("End") 
#so why to use else 
#when we want something to execute after the loop runs completely we can write it in else section
'''for example'''
str = "Siddarth"
for char in str:
    if(char=="a"):
        print("a found")
        break
    print(char)
else:print("end") #here else will execute only when the loop runs completely
#but here loop gets break when a is found so it won't be execute

print("End") #only this will be execute
