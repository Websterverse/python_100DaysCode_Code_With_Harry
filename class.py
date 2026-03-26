# Creating a class named Person
class Person:
    name = 'Kartik'
    age=20
    occupation='DBA'

    def info(self):
        print(f'Name : {self.name}, Age : {self.age}, Occupation : {self.occupation}')

# Creating an object of the class Person and accessing its attributes and method
# Self parameter is used to refer to the current instance of the class. 
# It allows us to access the attributes and methods of the class within its own definition.
#  When we create an object of the class, we can use the self parameter to set or get the values of the attributes for that specific object.
person1 = Person()
person1.name = 'Rohit'
person1.age = '26'
person1.occupation = 'Accountant'
person1.info()

person2 = Person()
person2.info()
