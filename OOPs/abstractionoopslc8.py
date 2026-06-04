
# class Car:
#     def __init__(self):
#         self.acc = False
#         self.brk = False
#         self.clutch = False
#     def Start(self):
#         self.clutch = True #these details gets hidden 
#         self.acc = True
#         print("car started...") #only this will get printed as necessary details 

# #abstraction hiding the implementation details and showing only essential features

# car1 = Car()
# car1.Start()

'''all the code till now that we have written is examp of encapsulation'''

'''practice quiz 2'''
class Account:
    def __init__(self,balance,accNum):
        self.bal = balance
        self.accNum = accNum
    #debit method
    def debitmeth(self,amount):
        self.bal -= amount
        print("Rs.",amount,"Was debited from your bankacc")
        print("Remaining balance is: ",self.get_balance())

    def creditmeth(self,amount):
        self.bal += amount
        print("Rs.",amount,"Was credited to your bankacc")
        print("Remaining balance is: ",self.get_balance())

    def get_balance(self):
        return self.bal



acc1 = Account(3000,95096347321)
# print(acc1.bal)
# print(acc1.accNum)
acc1.debitmeth(1000)
acc1.creditmeth(5000)
        