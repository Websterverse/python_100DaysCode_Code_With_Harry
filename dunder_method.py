# Dunder methods (short for “double underscore” methods) in Python are special methods with names like:
# __init__, __str__, __len__, __add__

# They are also called magic methods and are used to define how objects behave with built-in operations.

# 🔹 Why they are used

# Dunder methods let you customize object behavior, like:

# initialization
# printing
# addition
# comparison
# length, etc.

# Common dunder methods
# 1. __init__ (constructor)
class Persons:
    def __init__(self, name):
        self.name = name

# 👉 Called when object is created

# 2. __str__ (user-friendly string)
class Person:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"Person: {self.name}"

p = Person("Rahul")
print(p)

# 👉 Output:
# Person: Rahul


# 3. __repr__ (developer-friendly string)
def __repr__(self):
    return f"Person('{self.name}')"

# 4. __len__

class MyList:
    def __init__(self, items):
        self.items = items

    def __len__(self):
        return len(self.items)

obj = MyList([1,2,3])
print(len(obj))   # 3

#5.   __add__
class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return self.value + other.value
    
 

a = Number(5)
b = Number(10)
print(a + b)   # 15

