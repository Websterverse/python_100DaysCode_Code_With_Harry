#In Python, a class method as an alternative constructor is a method that creates an instance of the class,
#  but not using the usual __init__ constructor directly. Instead, it provides another way to initialize objects,
#  often from different types of input.

# 🔹 What is a Class Method?

# A class method is defined using the @classmethod decorator and takes cls (the class itself) as the first argument instead of self.

# 🔹 Why Use It as an Alternative Constructor?

# Sometimes you want to create objects in different ways, for example:

# From a string
# From a file
# With default or modified values

# Instead of overloading __init__ (which Python doesn’t support well), we use class methods.

class Employee:
    def __init__(self,name, salary):
        self.name = name
        self.salary = salary
    #Class Method as Alternative Constructor
    @classmethod
    def fromstr(cls,string):
        return cls(string.split('-')[0] , int(string.split('-')[1]))

    def show(self):
        print(f"The name of the employee is : {self.name} and their salary is : {self.salary}")



string = 'ROHIT-100000000'
emp1 = Employee('Kartik', 500000000)
emp1.show()

emp2 = Employee.fromstr(string)
emp2.show()
print(type(emp2.salary))
