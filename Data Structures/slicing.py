str = "balbasaur"
# print(str[ 4:len(str)]) #[0: ] len(str) shows till last
# print(str[ :4]) #[0:4]

'''negative index'''
# print(str[-4:-1])


'''string Function '''
str1 = "i am batman"
# print(str1.endswith("man"))
# print(str1.capitalize()) ,,,it doees not do chaanges in
# old str
'''for changes in old str we can write'''
# str1 = str1.capitalize()
# print(str1)  #here it always gets capitalize now
'''to replace all occurences of anyleetter or word'''
# print(str1.replace("m","x"))
#print(str1.replace("batman","wonder women"))
'''to find any word or letter'''
# print(str1.find("bat"))   #5
# print(str.find("x")) #-1 as x does't exist in str1
'''to find the number of occurence'''
print(str1.count("m")) 
#as m has occur two times