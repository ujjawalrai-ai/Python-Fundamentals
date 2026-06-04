# count =1  #starting val of count
# while count<=5:  #condn 
#     print("Hello") 
#     count +=1 #after printing the val count incres by 1
#     print(count) #to know the last val of our count
'''print numb from 1 to 5'''
# i =1
# while i<=5:
#     print(i)
#     i+=1
# print("Loop Ended")
'''print the number 5 to 1'''
# i =5
# while i>=1:
#     print(i)
#     i-=1
#print("Loop Ended")
'''practice quiz'''
#solution 1
# i = 1
# while i<=100:
#     print (i)
#     i+=1
# print("Loop Ended")    

#solution 2
# i = 100
# while i>=1:  #stopping condition
#     print (i)
#     i-=1
# print("Loop Ended")    

#solution 3
#printing table with the help of while loop
# n = int(input("Enter the number: ")) #taking the input
# i =1
# while i<=10: #in table only the numb multiply is changing so loop for that iterations
#     print(n*i) #number get multiply by i
#     i+=1
# print("Loop Ended")   
#  
#solution 4
#print the following list using the loop
nums = [1,4,9,16,25,36,49,64,81,100]
heroes = ["Ironman","Thor","Superman","Batman"]
# # print(len(nums))
# idx = 0  #index starts from 0 
# while idx < len(nums): #as list length is 10 but idx goes till 9
#     print(nums[idx]) #num[0],num[1],......
#     idx +=1
'''same logic to print elements of heroes'''
# idx = 0
# while idx<len(heroes):
#     print(heroes[idx])
#     idx+=1

#solution 5
tuple1 = (1,4,9,16,25,36,49,64,81,100)
i = 0
x = 49
while i<len(tuple1):    #here the loop will run till the length of the tuple
    #when it finds the element it will print then again run till it's len
    if (tuple1[i]==x):{
        print ("the idx of x is:",i)
        
    }
    else:
        print("Finding.....")
    i+=1


        

  