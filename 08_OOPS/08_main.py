class Shape:
    def __init__(self,length,width):
        self.length = length
        self.width = width
        
    def area(self):
        return f"{self.length} {self.width}"

class Square(Shape):
    def __init__(self,length,width):
        super().__init__(length,width)
        
    def area(self):
        return self.length*self.width
    
class Cube(Square):
    def __init__(self,length,width,height):
        super().__init__(length,width)
        self.height = height
    
    def area(self):
        return super().area() * self.height

areas = [Shape(2,3),Square(4,6),Cube(4,6,7)]
for i in areas:
    print(i.area())
