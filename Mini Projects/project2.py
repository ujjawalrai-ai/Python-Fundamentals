'''write a program to generate a random number that ask the user to guess it
if the player's guess is higher than the actual number the program displays "Lower number 
please,"similarly if the user's guess is too low the program prints
higher number please , when the user guess the correct number the program displays
the number of guesses the player used to arrive at the number'''
import random
n = random.randint(1,10) #to generate  the random number 
a=-1 #a will never = -1 hence  condition will remain true always
guesses = 0 #initializing number of guess

while(a!=n): #the loop will run till we find the number
    
    a = int(input("Guess the Number: "))
    if(a>n):
        print(f"Lower number please!!")
        guesses+=1 #if condition is not true guess gets incremented
    elif(a<n):
        print("Higher number please")
        guesses+=1  #as the loop keep running the number of guess gets incresed
    else:
        print(f"you have guessed the number {n} correctly in {guesses} attempt")



