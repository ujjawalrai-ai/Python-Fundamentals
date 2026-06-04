'''break statement'''
# i =1 
# while i <=5:
#     print(i)
#     if (i==3):
#         break
#     i+=1
# print("end of the loop")

'''continue statement'''    
# i =0 
# while i <=5:
#     if (i==3):
#         i+=1   #when i =3 the iteration get inc by 1
#         #and it get skip and we move forward

#         continue #after this statement everything get skip
#     print(i)
#     i+=1
# print("end of the loop")

'''to print odd numbers <=10'''
i=1
while i <=10:
    if(i%2==0):
        i+=1 #this step is to move on next iteration
        continue 
    print(i)
    i+=1
 