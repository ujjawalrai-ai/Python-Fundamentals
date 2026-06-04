# collection ={1,2,3,3,4,4,4,"hello","hello",3.4,(1,2,3)}
# print(collection)
# print(len(collection)) #total numb of unique items

# print(type(collection))

'''empty sets'''
# set1 = set()  #empty set; syntax to create
# print(type(set1))

# set2 = {}  #wrong syntax type is dict
# print(type(set2))

'''sets method'''
#to add an element

set1= set()
set1.add(1)
set1.add(2)
set1.add("siddharth") #string
set1.add(4)
set1.add((11,22,33,14,5)) #tuples

#to remove an element
set1.remove(2)
#set1.remove(8) # 8 is not an element of set >>>> shows error
#set1.add([1,2,3]) #adding list >>> shows error
#as in set only immutable value can be added not mutable value
# print(len(set1))
'''to empties the set'''
# set1.clear()  #empties the set
# print(len(set1)) #must be 0
# print(set1)

#to remove a random value or
#to pop out or generate some random value from a set
# print(set1.pop())
# print(set1.pop())

'''union and intersection of set'''

set2 = {"ujjawal","mukesh","siddharth"}
#combine both sets values &return new
print(set1.union(set2)) # combination of both the sets
#combines common values & return new values
print(set1.intersection(set2)) #siddharth