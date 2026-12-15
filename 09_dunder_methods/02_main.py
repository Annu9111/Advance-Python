class Amount:
    def __init__(self,money):
        self.money = money
    
    def __eq__(self,other):
        return self.money == other.money

    def __lt__(self,other):
        return self.money < other.money
    
    def __le__(self,other):
        return self.money > other.money


a = Amount(100)
b = Amount(100)

print(a == b)
print(a<b)
print(a>b)


    
    