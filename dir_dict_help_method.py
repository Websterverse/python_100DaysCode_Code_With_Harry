# dir method -> In Python, dir() is a built-in function used to list the attributes and methods of an object.
x = [1,2,3]
print(dir(x))

#Output : ['__add__', '__class__', '__class_getitem__', '__contains__', '__delattr__', '__delitem__',
#  '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getitem__', 
# '__getstate__', '__gt__', '__hash__', '__iadd__', '__imul__', '__init__', '__init_subclass__',
#  '__iter__', '__le__', '__len__', '__lt__', '__mul__', '__ne__', '__new__', '__reduce__', '__reduce_ex__',
#  '__repr__', '__reversed__', '__rmul__', '__setattr__', '__setitem__', '__sizeof__', '__str__', '__subclasshook__', 
# 'append', 'clear', 'copy', 'count', 'extend', 'index', 'insert', 'pop', 'remove', 'reverse', 'sort']


# What is __dict__?
# It is a dictionary that contains an object’s namespace (its variables and their values).

class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary    
        self.version = 4.101

emp1 = Employee('KARTIK',20000000)
print(emp1.__dict__)    #output : {'name': 'KARTIK', 'salary': 20000000, 'version': 4.101}


#In Python, help() is a built-in function used to get documentation about objects, functions, modules, classes, etc.

print(help(emp1))

# output
# Help on Employee in module __main__ object:

# class Employee(builtins.object)
#  |  Employee(name, salary)
#  |
#  |  Methods defined here:
#  |
#  |  __init__(self, name, salary)
#  |      Initialize self.  See help(type(self)) for accurate signature.
#  |
#  |  ----------------------------------------------------------------------
#  |  Data descriptors defined here:
#  |
# Help on Employee in module __main__ object:

# class Employee(builtins.object)
#  |  Employee(name, salary)
#  |
#  |  Methods defined here:
#  |
#  |  __init__(self, name, salary)
#  |      Initialize self.  See help(type(self)) for accurate signature.
#  |
#  |  ----------------------------------------------------------------------
#  |  Data descriptors defined here:
#  |
#  |  __dict__
#  |      dictionary for instance variables
#  |
#  |  __weakref__
#  |      list of weak references to the object

#  |  Methods defined here:
#  |
#  |  __init__(self, name, salary)
#  |      Initialize self.  See help(type(self)) for accurate signature.
#  |
#  |  ----------------------------------------------------------------------
#  |  Data descriptors defined here:
#  |
#  |
#  |  __dict__
#  |      dictionary for instance variables
#  |
#  |  __weakref__
#  |      list of weak references to the object








