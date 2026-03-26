#Multiple Inheritance in Python is when a child class inherits from more than one parent class.

# This allows the child class to access attributes and methods from multiple parent classes.

# 💡 Python uses MRO (Method Resolution Order): it searches for methods from left to right in the parent classes list.

#🔹 Key Points
# Child inherits from multiple parents
# Left-to-right order matters (MRO)
# Can override parent methods
# super() follows MRO in multiple inheritance
# Powerful but can be complex if not used carefully

class Animal:
    def __init__(self , name , nick_name):
        self.name = name 
        self.nick_name = nick_name

    def sound(self):
        print("Animal Sound 🐵😺")

    def show(self):
        print(f"Animal: {self.name} , Nick Name: {self.nick_name}" )

class Dog():

    def sound(self):
        print("WOOF WOOF 🐶🐶")
       


class pug(Dog , Animal):
    pass


puppy = pug("Dog" , "Jimmy")
puppy.show()
puppy.sound()
print(pug.mro())    #MRO -> Method Resolution Order


