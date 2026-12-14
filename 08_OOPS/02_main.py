class Student:
    def __init__(self,name:str,age:int,marks:list[int]) -> None:
        self.name = name
        self.marks = marks
        self.age = age
    
    def total(self):
        return sum(self.marks)
    
    def avg(self):
        return sum(self.marks)//len(self.marks)
    
    def grade(self):
        avg = sum(self.marks)//len(self.marks)
        if avg > 60:
            return "A"
        else:
            return "C"

s1 = Student("Annu",20,[23,45,67,89,100])
s1.grade()
        