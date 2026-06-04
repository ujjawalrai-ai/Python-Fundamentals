'''deleting a file using os module'''
# import os
# os.remove("demofile.txt") #when we run the file get deleted

'''practice ques'''
#solution 1
# with open("practice.txt","w") as f:
#     f.write("Hi everyone\nwe are learning file i/o\nusing java. \ni like programming in java. ")
# with open("practice.txt","r") as f:
#     data = f.read() #read the data

# # #we make changes in it
# new_data=data.replace("java","python") #as data is in string so 
# #we can use replace funct to replace it
# print(new_data)
# with open("practice.txt","w") as f: #we overwrite the data with new data
#     f.write(new_data)

#solution 2 
#for funct
# def check_for_word():
#     with open("practice.txt","r") as f:
#      data = f.read()
#     #  word="learning"
#     #  if(word in data) can be also written as below
#     if(data.find("learning") != -1): #if learning word is there
#         #then the index != -1 as it will have diff index
#         print("Found") #as it is there in file so found
#     else:print("Not found")  

# check_for_word() #calling the function
 #solution for 3
# def check_for_line():
   
#    word ="learning"
#    data=True #means valid data if we reach in last 
#    #there were no valid data only space would be there
#    line_no=1 #initialising line no.
#    with open("practice.txt","r") as f:
#       while data: #here condition is until the data is valid or True
#          data = f.readline() #reads line by line
#          if(word in data): # searches word in data if there is
#             print(line_no) #print the line no
#             return 
#          line_no+=1 
#       else: return -1 
# print(check_for_line())

'''solution 4'''
count = 0  #initialising count variable always before opening the file 

with open("demofile.txt","r") as f:
    data=(f.read())
    #print(data) #here's data is in print format
    # num = ""
    # for i in range (len(data)):
    #     if(data[i]==","):#as in data i == , means we have got the numb before ,
    #         print(int(num)) #as we have reached to comma print the num
    #         num=""  #and again intialise the num by empty space
    #     else:
    #         num+=data[i]  #increment after the num if , not found
#here it will print the complete numb in the file    
#insted of this we can also do
nums=data.split(",") #here , is our separator based on , data get separated
#and stored in nums as strings then we type cast it in int  
for val in nums:  #loop for all value in nums
    if(int(val)%2 == 0):
        count+=1
print(count)




