class Point:
    def __init__(self,x,y):
        self.x = x
        self.y = y
    
    def __str__(self):
        return "Hello"
    
    def __repr__(self):
        return "this is repr"

p = Point(2,3)
print(p)
print(repr(p))


        