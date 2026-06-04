#nested dictionaries [adding dict in dict]
student = {
    "name" : "siddarth",
    "result of CA": {
        "2022" : "fail",
        "2023" :"fail",
        "2024" : "pending"
    }
}
'''nested dictionary'''

# print(student) #to access elements of student
# print(student["result of CA"]) #to access elements of results of CA
# print(student["result of CA"]["2022"]) #to access particular elements of nested dictionary 
# print(student["board"])  #gives error as "board key does not exist"
# print(student.keys()) #to print all the keys in dict
# print (list(student.keys())) #to covert the keys in to a list
# print (tuple(student.keys())) #to convert it in tuple
# print(len(list(student.keys())))  #to print total keys either can print len of list
# print(len(student)) #or can print len of dictionary

'''to return the values'''
# print(student.values()) #return the values
# print(list(student.values())) #return the values in form of string and dict

'''to return all the keys val pairs as tuples'''
# print(student.items()) #print keys and values
# print(list(student.items())) #to print the keys and values in form od list
# pairs = list(student.items())
# print(pairs[0]) #we can access the element of list at the entered idx

'''to return the key according the value'''
# print(student["name"])
# print(student.get("name"))    #same value from both

# #why need of this two methodss to get the same value
# #print(student["name2"])  #error
# print(student.get("name2"))    #no error -> return None
#here name2 key doesn't exist in dict

'''to inserts the specified items to the dictionary'''
# student.update ({"Village":"Tadwa"})   #insert the specified items to the dict
#or
# new_dict = {"Village":"Tadwa","Gender":"Not confirm"} 
# student.update(new_dict)  #can also be done in this way

new_dict = {"name":"vivek"} #using the old key 

#here it replace the old value of this key with the new one
#as in dict duplicate keys are not allowed

student.update(new_dict)  
print(student) 