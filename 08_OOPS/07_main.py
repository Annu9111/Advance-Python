class Vehicle:
    def __init__(self,brand:str):
        self.brand = brand
    

class Car(Vehicle):
    def __init__(self,name,brand,fuel):
        super().__init__(brand)
        self.name = name
        self.fuel = fuel
    
    def display(self):
        print(f"{self.name} {self.fuel} {self.brand}")
        
car = Car("bmw","xyz","high")
car.display()

