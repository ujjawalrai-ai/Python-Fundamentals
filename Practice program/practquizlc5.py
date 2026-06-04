'''print the elements of  folowing list using loop
[1,4,9,16,25,36,49,81,100]
solution 1'''
# lst = [1,4,9,16,25,36,49,81,100]
# for i in lst:
#     print(i)
#     i+=1

'''search for numb x in given tuple
(1,4,9,16,25,36,49,81,100)
solution 2'''
# tup1 = (1,4,9,16,25,36,49,64,81,100,49)
# x = 49
# idx = 0
# for i in tup1:
#     if (i ==x):
#          print("number found at idx ",idx)
#          break #if we want to find numb one time and then want to quit
#     #then we use break statement
#     idx +=1

'''range()'''
# seq = range(5)
# print(seq) #here numb won't get print
# #to print the number we can write
# print(seq[0])
# print(seq[1])
# print(seq[2])
# print(seq[3])  #here we can print it through the idx

#or through the loop
# for i in seq:
#     print(i) #will print all the numb in such range

'''enteries in range'''

# for i in range(10): #range(stop)
#     print (i)
#for i in range(3,10): #range(start,stop)
#     print(i)
#for i in range(2,10,3): #range(start,stop,step size)
    #print(i)    

'''to print even number in range of 100'''
# for i in range (2,100,2):
#     print (i)

'''to print odd number in range of 100
 using for loop'''
for i in range (1,100,2):
    print(i)