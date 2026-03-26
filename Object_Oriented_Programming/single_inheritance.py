#Single Inheritance in Python is a type of object-oriented programming where a child class inherits from only one parent class.
# It allows the child class to reuse the properties and methods of the parent class.

class Animal:
    def __init__(self , name , nick_name):
        self.name = name 
        self.nick_name = nick_name

    def sound(self):
        print("Animal Sound")

    def show(self):
        print(f"Animal: {self.name} , Nick Name: {self.nick_name}" )

class Dog(Animal):

    def sound(self):
        print("WOOF WOOF")
        super().sound()


germany_sheperd = Dog("Dog" , "Rocky")
germany_sheperd.show()
germany_sheperd.sound()