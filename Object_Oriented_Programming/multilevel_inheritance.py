# Multilevel Inheritance in Python is when a class is derived from a child class, forming a chain of inheritance.

# It’s like a hierarchy:

# Grandparent → Parent → Child

# Child inherits from Parent, which inherits from Grandparent.
# Child gets access to methods and attributes of both Parent and Grandparent.
#Animal -----> Dog -----------> Pug

class Animal:
    def __init__(self , name , nick_name):
        self.name = name 
        self.nick_name = nick_name

    def eat(self):
        print("Animal eat 🐵😺")

    def show(self):
        print(f"Animal: {self.name} , Nick Name: {self.nick_name}" )

class Dog(Animal):

    def sound(self):
        print("WOOF WOOF 🐶🐶")
       


class pug(Dog):
    def play(self):
        print("Pug play ⛹️‍♂️")


puppy = pug("Dog" , "Jimmy")
puppy.show()
puppy.eat()
puppy.sound()
puppy.play()
