'''snake water gun project
1 for snake
-1 for water
0 for gun
'''
import random #random library import
#here now our game has  became perfect
computer = random.choice([-1,0,1]) #here we already define that computer chose what 
#so here we define random no. for computer to chose via chatgpt
#  random.choice is used to chose random no. from given no.

youstr = input("Enter your choice: ")
youDict = {"s":1,"w":-1,"g":0}
reverseDict = {1:"Snake",-1:"Water",0:"Gun"}
you = youDict[youstr]

#by now we have 2 numbers(variables),you and computer

print(f"You chose {reverseDict[you]}\nComputer chose {reverseDict[computer]}")
#here we chose reverse dict because it and convert the no. in to snake gun and water
if(computer ==you):
    print("It's a draw")
else:
    '''
    if(computer ==-1 and you==1): #-2
        print("You win!")
    elif(computer==-1 and you==0):#-1
        print("You Lose!")
    elif(computer==1 and  you==-1):#2
        print("You lose!")
    elif(computer==1 and  you==0):#1
        print("You win!")
    elif(computer ==0 and you ==-1): #1
        print("You win!")
    elif(computer ==0 and you ==1): #-1
        print("You lose!")

        here we can observe pattern in above logic and write it in short
        like here when (computer - you) = 1 or -2 you win
'''
    if((computer-you)==1 or (computer-you)==-2):
     print("You win!") #here the if is diff from upper if loop
    else:
     print("You lose!")
    # else:
    #     print("something went wrong!")
#here we will put input s,w,g and based on that we get output win or lose