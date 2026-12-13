class Student:
    #attributes
    roll_no = 0
    name = " "
    gender = " "
    age = 0
    
    def set_details(self):
        self.roll_no = int(input("Enter roll: "))
        self.name = input("Enter name: ")
        self.gender = input("Enter gender: ")
        self.age = int(input("Enter age: "))

    
    def display_details(self):      #methods
        print(f"name of the object is {self.name}")
 
 
#object   
student1 = Student()  #object
print(student1)
print(student1.roll_no)
student1.name = "Annu"
print(student1.name)
student1.display_details()

student2=Student()
student2.set_details()
