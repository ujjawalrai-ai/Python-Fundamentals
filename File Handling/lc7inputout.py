# f = open("lc7demo.txt","r") #for reading the data

# data = f.read(9) #returns 9 char from starting including space
# data = f.read() #returns data of our entire file
# data  = f.readline() #read one line at a time
#returns space for endline as it is hidden in the line if we execute it again
#it will print next line
# data2  = f.readline()

# print(data) 
# print(data2) #and the space for end(/n) line will also get print 
# print(type(data)) #str is the data type
# f.close() #closes the file we have opened

'''writing to a file '''
# f= open("lc7demo.txt","w") #overwrite the complete data
# line1 =f.write(" I want to learn java script tomorrow. 35353")
#after executing this when we go to our file the complete data 
#will get overwrite by the new one

# f1= open("lc7demo.txt","a") #add the data
# line2 = f1.write("then i will move to react js")#adds data in the same line 
# line3= f1.write("\n After that i will move to web dev") #adds data in next line as endl is specified
#after executing the data will be added in the file
#in the same manner it is written here

#f.close()
# f1.close()

'''opening the file that doesn't exist'''
# f= open("sample.txt","w") #write mode
#  #when we run it this file
# #will get created by python and we can write anything in it
# f1 =open("sample2.txt","a") #append mode
# #sample2.txt file get created by python and we can add
# # anything in it
# f1.close()
# # f.close()

'''to perform two operation together'''
# f= open("sample2.txt","r+") #open for reading and writing
#it's overwrite the written txt
# f.write("abc") #it overwrites e.g thi gets overwrite by abc
# print(f.read()) #read the file after 
#overwriting 'the' by 'abc' now the pointer is at 's'
#so it will print from s
# f.close()

'''w+ mode'''
# f= open("sample2.txt","w+")
# print(f.read()) #print empty space as it is 
#opened in truncated mode so the data get wiped out
# f.write("abc")#adds this in file  #empty space will get printed
#but abc gets added on the file
# f.close()

'''a+ mode append mode '''
# f = open("sample2.txt","a+")
# print(f.read()) #here space will be print as 
# #pointer is at the end of the file
# f.write("abc") #abc gets appended in the file not overwrite append
# f.close()

'''with syntax'''
#to open a file and read the data in it 
#using with syntax
# with open("sample.txt","r") as f:
#     data = f.read()
#     print(data) #we get the data printed written in the file
#when using with syntax we don't have to close the file
#with does this by itself

'''opening file in write mode'''
# with open("sample.txt","w") as f:
#     f.write("new data") #the old data gets wiped and this new data will get stored in the file


