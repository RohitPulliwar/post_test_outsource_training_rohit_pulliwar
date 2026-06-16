class BankAccount:
    __balance=10000
    def __init__(self):
        self.__balance=10000

    def deposit(self,amount):
        self.__balance+=amount
        print(f"new bal: {self.__balance}")
    def withdraw(self,amount):
        if amount>self.__balance:
            print("insufficient fund")
        else:
            self.__balance-=amount
            print(f"new bal after withdrawal:{self.__balance}")

    def get_bal(self):
        print(f"balance: {self.__balance}")

acc1=BankAccount()
acc1.deposit(5000)
acc1.withdraw(10000)
acc1.get_bal()

print("2nd obj")

acc2=BankAccount()
acc2.deposit(5000)
acc2.withdraw(10000)
acc2.get_bal()