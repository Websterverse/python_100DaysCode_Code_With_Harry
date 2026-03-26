# In Python, there are three types of access modifiers: 
# public, protected, and private.
# 1. Public: Attributes and methods that are declared as public can be accessed from anywhere, both inside and outside the class.
# 2. Protected: Attributes and methods that are declared as protected can be accessed within the
# class and its subclasses, but not from outside the class.
# 3. Private: Attributes and methods that are declared as private can only be accessed within
# the class in which they are defined.

class Employee:
    def __init__(self):
        self.__name = "John Doe"  # Private attribute
        self.age = 30  # Public attribute
        self._salary = 50000  # Protected attribute


a = Employee()
print(a.age)  # Output: 30
print(a._salary)  # Output: 50000
#print(a.__name)  # Error: AttributeError
print(a._Employee__name) # Output: John Doe (name mangling allows access)
#print(a.__dir__())  # Output: ['_Employee__name', 'age', '__module__', '__init__', '__dict__', '__weakref__', '__doc__']
#What is name mangling?
# Name mangling is a mechanism in Python that allows private attributes to be accessed
#  in a way that prevents accidental access from outside the class. 
# When an attribute is defined with double underscores 
# (e.g., __name), Python internally changes its name to include the class name 
# (e.g., _Employee__name). This makes it harder to access the attribute directly,
#  but it can still be accessed using the mangled name if needed.    
