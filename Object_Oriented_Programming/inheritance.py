# Inheritance is a fundamental concept in object-oriented programming (OOP) that allows a new class
#  (called a child or subclass) to inherit properties and behaviors (attributes and methods) from an existing class (called a parent or superclass).
#  This promotes code reusability and establishes a natural hierarchical relationship between classes.
#Types of Inheritance:
#1. Single Inheritance: A child class inherits from a single parent class.
#2. Multiple Inheritance: A child class inherits from more than one parent class.
#3. Multilevel Inheritance: A child class inherits from a parent class, which in turn inherits from another parent class.
#4. Hierarchical Inheritance: Multiple child classes inherit from a single parent class.
#5. Hybrid Inheritance: A combination of two or more types of inheritance.


class employee:
    def __init__(self,id,name):
        self.id=id
        self.name=name

    def show(self):
        print(f"Employee id: {self.id} and Employee name: {self.name}")

emp1 = employee(101, 'Kartik')
emp1.show()

class manager(employee):
   
    def default(self):
        print("This is a manager class")


mng1 = manager(102 , 'Rohit kumar')
mng1.default()
mng1.show()

