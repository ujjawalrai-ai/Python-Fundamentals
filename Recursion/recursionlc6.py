#printing no. using recursion
# def show(n):
#     if(n==0): #base case act as condition to stop the loop
#         return
#     print(n)
#     show(n-1)      #funct call itself for n-1 recursion
#     print("END")

# show(5)
#show(3) 
'''here END get printed 3 times as the layer of call stack get's deleted
it will  check that were there any work to do
like when layer of n=1 deleted end execute same happen till n =3 layer get deleted '''

#factorial using recursion
# def fact(n):
#     if(n==0 or n==1): #base class as 0! = 1 and 1! = 1
#         return 1
#     else: return n*fact(n-1)
# print(fact(6))

'''practice quiz'''
#solution 1
# def Calc_sum(n):
#     if (n==0):
#         return 0
     
#     return (Calc_sum(n-1)+n)
       
# print(Calc_sum(10))    

#solution 2
# def list_el(lst1,idx=0): #passing idx starting value as 0
#     if (idx==len(lst1)): # base case if idx == len(lst1)
#         return 
#     print(lst1[idx]) #it printed value at idx 0 then so on
#     list_el(lst1,idx+1) #here for recursion we again call the funct 

# lst = ["a","b","c","d","e"]
# print(list_el(lst))