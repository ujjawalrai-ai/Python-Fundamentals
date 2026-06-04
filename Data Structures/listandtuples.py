#slicing in list
#list = [45,65,76,89,34,30]
# print(list[1:4]) 
# print(list[1:])   #1:len(list)
# print(list[:4]) # 0:4
# print(list[-3:-1])  

'''list method'''
# list.append(98) 
# print(list)  #add element
# list.sort()
# print(list)    #sorts in ascending order
# #list.sort(reverse = True)
# print(list)   #sorts in descending order
# list.reverse()
# print(list)   #to reverse the order
# list.insert(1,78)   #to insert elements at desired index
# print(list)
# lst = ["d","z","c","x"]
# # lst.sort()   #we can also sort charac in a list
# # lst.reverse()
# lst.remove("z") #funct remove the value from lst
# lst.pop(2) #funct delete the value of lst at particular index
# print(lst)


'''tuples datatype'''
# #immutable just like string
# tup = (2,4,5,6)
# print(tup[3])
# print(tup[1])
# tup[0] = 4 #error as we can't change or assign value in tuple 
# tup=(1,)
# print(type(tup)) #1 with , has type tuple
# tup =(1)  
# print(type(tup)) #1 without , has type int
# tup= (1.0)
# print(type(tup))#1.0 without , has type float
# tup = ("hello")

# #hello without , has  type string not tuple
# print(type(tup))

'''slicing in tuples'''
# tup = (1,2,3,1,5)
# print(tup[:3])

'''funct in tuples'''
# print(tup.index(1)) #returns index of element at first occurrence
# print(tup.count(1)) #returns number of time it had occur

