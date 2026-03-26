# Constructor is a special method in Python that is automatically called when an object of a class is created.
#  It is used to initialize the attributes of the class with specific values when an object is instantiated.
# Types of constructors in Python:
# 1. Default Constructor: A constructor that takes no parameters and initializes the attributes with default values.
# 2. Parameterized Constructor: A constructor that takes parameters and initializes the attributes with the provided values.
# 3. Copy Constructor: A constructor that creates a new object as a copy of an existing object.
# In Python, we can define a constructor using the __init__ method. The __init__ method is called automatically when an object of the class is created, and it can take parameters to initialize the attributes of the class.   
# The __init__ method is defined with the following syntax:
# def __init__(self, parameters):                

class Person:
    name = "Kartik"
    age=20
    occupation='DBA'

    def __init__(self , name , age , occupation):
        print("Constructor is called")
        self.name = name
        self.age = age
        self.occupation = occupation

     

    def info(self):
        print(f"Name : {self.name} , Age : {self.age} , Occupation : {self.occupation}")

person1 = Person("Rohit kumar" , 26, "Accountant")
person1.info()

person2 = Person("Aditi", 30, "Designer")
person2.info()
