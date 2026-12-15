from abc import ABC, abstractmethod

class Shape(ABC):
    
    @abstractmethod
    def area(self):
        pass
    
    @abstractmethod
    def perimeter(self):
        pass

class Rectangle(Shape):
    def __init__(self,l,w):
        self.l = l
        self.w = w
    
    def area(self):
        return self.l*self.w
    
    def perimeter(self):
        return 2*(self.l + self.w)

r = Rectangle(2,3)
print(r.area())
print(r.perimeter())

    