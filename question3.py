from abc import ABC,abstractmethod

class payment:
    @abstractmethod
    def pay(self):
        pass
    @abstractmethod
    def reciept(self):
        pass

class gpay(payment):
    def pay(self):
        print("payment done succsessfully")
    def reciept(self):
        print("reciept printed")

class creditcard(payment):
    def pay(self):
        print("payment done succsessfully")
    def reciept(self):
        print("reciept printed")
print("gpay class")
g=gpay()
g.pay()
g.reciept()
print("credit card class")
c=creditcard()
c.pay()
c.reciept()
