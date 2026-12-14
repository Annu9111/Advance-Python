class Bank:
    def __init__(self,name,balance):
        self.name = name
        self.__balance = balance
    
    def deposit(self,new_amount):
        self.__balance+=new_amount
    
    def withdrawal(self,new_amount):
        self.__balance-=new_amount
    
    def bal(self):
        return self.__balance


p1 = Bank("Annu",100) 
p1.deposit(2000)
print(p1.bal())
p1.withdrawal(2000)
print(p1.bal())




# print(p1.__balance)
