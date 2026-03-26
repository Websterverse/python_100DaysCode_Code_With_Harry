#Hybrid Inheritance in Python is a combination of two or more types of inheritance (single, multiple, multilevel, hierarchical) in a single program.

# It’s used when a real-world scenario requires complex relationships between classes.

#🔹 Diagram of this Hybrid Inheritance
#          Animal
#         /      \
#    Mammal      Bird
#       |
#      Bat

# Animal → Mammal → Bat is multilevel
# Bird → Animal is single/hierarchical
# Together, it’s hybrid inheritance

#🔹 Key Points
# Combines multiple inheritance types in one program
# Can include:
# Single inheritance
# Multiple inheritance
# Multilevel inheritance
# Hierarchical inheritance
# Python uses MRO (Method Resolution Order) to resolve methods
# super() can be used in hybrid inheritance, but MRO must be considered


# Base class
class Animal:
    def eat(self):
        print("Animal eats food")

# Single inheritance
class Mammal(Animal):
    def walk(self):
        print("Mammal walks")

# Multiple inheritance
class Bird(Animal):
    def fly(self):
        print("Bird flies")

# Multilevel inheritance
class Bat(Mammal):
    def night_activity(self):
        print("Bat is active at night")

# Hybrid inheritance: Bat inherits Mammal (single + multilevel)
# Bird and Bat both inherit from Animal (hierarchical)
b = Bat()
b.eat()           # from Animal
b.walk()          # from Mammal
b.night_activity()  # from Bat

