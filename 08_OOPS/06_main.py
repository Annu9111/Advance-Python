class Animal:
    def __init__(self,name,age):
        self.name= name
        self.age = age
    
    def speak(self):
        print(f"{self.name} is Speaking")
    
    def sleep(self):
        print(f"{self.name} is sleeping")
        

class Dog(Animal):
    def bark(self):
        print(f"{self.name} is barking")

d1 = Dog("dog",3)
d1.sleep()
d1.speak()
d1.bark()

