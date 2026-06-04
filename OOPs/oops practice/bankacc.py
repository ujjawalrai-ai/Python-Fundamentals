'''here we have create different methods and performed
diff operation and have created diff obj to perform the operations'''
class BankAccount:
    
    
    def __init__(self,AccHolder,balance):
        self.AccHolder =AccHolder
        self.__balance =balance  #private variable (syntax __ write with 2 das)

    def deposit(self,amount):
        if amount>0:
            self.__balance+=amount
            print(f"{amount} has been deposited succesfully")
        else: print("Invalid deposit amount")
    def withdraw(self,amount):
        if amount>0:
            self.__balance-=amount
            print(f"{amount} has been deducted")
        else: print("Invalid amount  to withdram")
    def get_balance(self):
        return self.__balance
    def transfer(self,other_account,amount):
        if amount<=0:
            print("Invalid transfer amount")
        elif amount>self.__balance:
            print("Insufficient balance for transfer")
        else:
            self.__balance-=amount #deducting amount from 1st acc
            other_account.__balance +=amount #adding balance to 2nd acc
            print(f"{amount} has been succesfully transferred to {other_account.AccHolder}")

acc1 = BankAccount("ramesh",1000)
acc2 =BankAccount("sunidhi",5000)
acc1.deposit(500)
acc2.withdraw(2000)
acc1.transfer(acc2,200)
print(f"ramesh balance: {acc1.get_balance()}")
print(f"Sunidhi balance: {acc2.get_balance()}")