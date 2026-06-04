f=open("file.txt","r")
# lines =f.readlines() #read all lines
# print(lines,type(lines)) #give the list containig all the lines for new lines \n is there
'''for reading one line at a time
it gives output in form of string'''
# line1 = f.readline()
# print(line1,type(line1))

# line2 = f.readline()
# print(line2,type(line2))
# line3 = f.readline()
# print(line3,type(line3))
# line4 = f.readline()
# print(line4,type(line4))
# line5 = f.readline()
# print(line5=="") #true because there are only 4 lines and in line 5 only empty space is there

'''we can also do it using loop'''
# line = f.readline()
# while(line!=""): #condition
#     print(line)
#     line = f.readline() #after reading 1 line move to  next
#     #act as  increment 
# f.close()

'''practice set for file i/o'''
# f =open("poem.txt")
# line = f.read()

# if("twinkle" in line):
#     print("the word twinkle is present ")
# else:print("the word twinkle is not present")
# f.close()

'''make a game() functt which let the user play a game
and return the score as an integer you need to read a file hi-score.txt
which is either empty or contain previous hi score 
write a program to update the hi score whenever the game breaks the hi-score'''
#for game we will generate a random numb
# import random
# def game():
#     print("you're playing the game..")
#     score =random.randint(1,50) #genrate the random score
#     #fetch the hiscore
#     with open("hiscore.txt") as f: #read mode is default mode 
#         hiscore = f.read()
#         if(hiscore!= ""): #if hiscore is 0 then changes the hiscore into int
#             hiscore = int(hiscore)
#         else:
#             hiscore =0
#     print(f"Your Score: {score}")
#     if(score>hiscore): 
#         #write this hiscore to the file if score>hiscore then score will be our new hiscore
#         with open("hiscore.txt","w") as f: #here we are writing something so we have to open the file in w mode
#             f.write(str(score)) #it overwrites the score
# #here we have convert it into str because write funct takes input in string
#     return score
 
# game()

'''genrate multiplication table from 1 to 10 and write it to the diff files
and place them in a folder'''
# def generateTable(n):
#     table =""
#     for i in range(1,11):
#         table+= f"{n} X {i} = {n*i}\n"
#         with open(f"tables/table_{n}.txt","w") as f: #here the f string will make file of table of whateven numb will come
#             f.write(table)

# for i in range(1,11):
#     generateTable(i)

''' problem-4 a file contains word 'donkey' multiple times write code to
replace it with ##### by updating the same file'''
# word = 'donkey'
# with open("q4file.txt","r") as f:
#     line = f.read()
#     newline = line.replace(word,"####")

#     with open("q4file.txt","w") as f:
#         f.write(newline)
#         print(newline) 

'''problem-5,solve above problem and censored multiple words'''
# words = ["legs",'animal','tail']
# with open("q4file.txt","r") as f:
#     line = f.read()
#     for word in words:

#      newline = line.replace(word,"#"*len(word))

#     with open("q4file.txt","w") as f:
#         f.write(newline)
#         print(newline)

'''p6-write a program to find python word in the txt file'''
# with open("log.txt","r") as f:
#     line = f.read()
#     data = line.find("python")
#     if(data!=-1):
#         print("yes ")
#     else:print("no")
    #alterenate method
        # if("python" in line):
    #     print("yes the word is present")
    # else:print("no it is not present")

'''p7- if word found print the line nummb.'''
# with open("log.txt","r") as f:
#     lines= f.readlines()

#     line_no =1
#     word ="python"
    # data =True
    # while data: #until and unless data = something as data become equal to empty
        #space loop ends
        # data = f.readline() #here it will search line by line and then
        #show the output
        # if(word in data):
        #     print(f"found in line: {line_no}")
        # else:print("no clue")
        # line_no+=1

    #other meethod
    # for line in lines: #loop it search line in all lines that contains  the word
    #     if("python" in line):
    #         print(f"Yes it is present in line no: {line_no}")
    #     else:print("not found")
    #     line_no+=1
    
'''p-8 ->make a copy of file this.txt'''
# with open("this.txt","r") as f:
#     data = f.read() #here it readsnthe data in the file

# with open ("this_copy.txt","w") as f:
#     content = f.write(data) #here it writes the same data in copy of that file

'''p-9 -> find whether the two files are identical and 
matches the  content of another file'''
# with open("this.txt","r") as f:
#     data =f.read()

# with open("this_copy.txt","r") as f:
#     content = f.read()
#     if(data ==content):
#         print("yes both files are identical...")
#     else:print("No both files are not identical ")
  
'''p-10 -> to wipe out the content of a file '''
with open("p10file.txt","w") as f:
    dataWipe = f.write("") #overwrite every thing with empty space

'''p-11 -> renamed a file to "renamed_by_python.txt"'''
with open("this.txt","r") as f:
    content =f.read()

with open("renamed_by_python.txt","w") as f:
    data =f.write(content)