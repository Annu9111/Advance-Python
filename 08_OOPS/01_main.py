class Student:
    def __init__(self,name:str,roll:int,age:int)->None:
        self.name = name
        self.roll = roll
        self.age = age
    
    def display_details(self):      #methods
        print(f"name of the object is {self.name} {self.roll} {self.age}")
 
 
#object   
student1 = Student("annu",56,20)  #object
student1.display_details()
# print(student1)
# print(student1.roll_no)
# student1.name = "Annu"
# print(student1.name)
# student1.display_details()

# student2=Student()
# student2.set_details(1,"annu","femail",20)

