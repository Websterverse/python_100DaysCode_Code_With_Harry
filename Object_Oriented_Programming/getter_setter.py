# Getter and setter methods are used to access and modify the private attributes of a class.
# class Person:
#     def __init__(self, name, age):
#         self.__name = name
#         self.__age = age

#     # Getter method for name
#     def get_name(self):
#         return self.__name

#     # Setter method for name
#     def set_name(self, name):
#         self.__name = name

#     # Getter method for age
#     def get_age(self):
#         return self.__age

#     # Setter method for age
#     def set_age(self, age):
#         self.__age = age

# person = Person("Alice", 30)
# print(person.get_name())  # Output: Alice
# print(person.get_age())   # Output: 30

# person.set_name("Bob")
# person.set_age(35)
# print(person.get_name())  # Output: Bob
# print(person.get_age())   # Output: 35


# @property decorator can be used to create getter and setter methods in a more elegant way.
class Person:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, name):
        self.__name = name

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, age):
        self.__age = age


person = Person("Alice", 30)
print(person.name)
print(person.age)
person.name = "Bob"
person.age = 35 
print(person.name)
print(person.age)
       
