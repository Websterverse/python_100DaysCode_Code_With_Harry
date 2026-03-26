# Operator overloading in Python means giving custom behavior to operators (+, -, *, etc.) when they are used with objects.

# It is done using dunder (magic) methods.

# Common operators and methods
# Operator	Method
# +	__add__
# -	__sub__
# *	__mul__
# /	__truediv__
# ==	__eq__
# <	__lt__

# 🔹 Why use operator overloading?
# Makes code clean and readable
# Lets objects behave like built-in types

# Useful in:
# math operations
# data structures
# game development, graphics

# 🔹 Important notes
# Always use dunder methods
# Return appropriate values (object or primitive)
# Handle invalid types carefully

class vector:
    def __init__(self , i , j , k ):
        self.i = i
        self.j = j 
        self.k = k

    def __add__(self , other):  #operator overloading  , __add__ = dunder method (magic method)
        return {'i' : self.i + other.i , 'j' : self.j + other.j , 'k' : self.k + other.k}    
    

v1 = vector(2,4,6)
v2 = vector(8,10,12)
print(v1 + v2)

# {'i': 10, 'j': 14, 'k': 18}

