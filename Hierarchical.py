# Hierarchical Inheritance in Python occurs when multiple child classes inherit from a single parent class.

# It’s useful when different child classes share common functionality from one parent class.

# 🔹 Diagram

    #    Animal
    #   /      \
    # Dog       Cat

# Single parent → multiple children
# Children can have their own methods + inherited methods

# 🔹 Key Points
# One parent class
# Multiple child classes inherit from it
# Promotes code reuse
# Supports method overriding in child classes
# super() can be used in child classes if overriding parent methods

# Hierarchical inheritance is very common in real-world scenarios, like:

# Vehicle → Car, Bike, Truck
# Employee → Manager, Developer, Designer

class Animal:
    def eat(self):
        print("Animal eats food")

class Dog(Animal):
    def bark(self):
        print("Dog barks")

class Cat(Animal):
    def meow(self):
        print("Cat meows")

d = Dog()
c = Cat()

d.eat()   # inherited from Animal
d.bark()  # Dog's own method
c.eat()   # inherited from Animal
c.meow()  # Cat's own method


