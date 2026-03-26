# Method overriding in Python is an OOP concept where a child class provides its own implementation of a method that already exists in the parent class.
# 👉 Same method name in both parent and child
# 👉 Child version replaces parent version

# Why use method overriding?
# To modify behavior of parent class
# To implement runtime polymorphism
# To extend functionality while keeping same method name

# 🔹 Important rules
# Method name must be same
# Parameters should usually be same
# Works only with inheritance

class Animal:
    def sound(self):
        print("ANIMAL SOUND")

class Dog(Animal):
    def sound(self):   #method overriding
        print("WOOF WOOF")
        super().sound()

pug = Dog()
pug.sound()