class Student:
    school = "SD Jain Modern School"
    
    def __init__(self,name):
        self.name = name

s1 = Student("annu")
print(s1.name)
print(s1.school)

s2 = Student("priya")
print(s2.name)
print(s2.school)


print(Student.school)


