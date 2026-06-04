'''if __name__==__main__ in python
evaluates to the name of the module in python from where the program is ran'''
def myFunc():
    print("Hello")

if(__name__ =="__main__"):
    #if this code is directly executed by running the file it is present in
    print("we are directly running this code ")
    #if we run this from this file we get this output
    #but we run this  file from main we don't get any output
    myFunc() #calling the  funct in this file

    print(__name__) #returns __main__ which means this code is run from module file itself
#but if we run the main file