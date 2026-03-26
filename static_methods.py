# Static methods are methods that belong to a class rather than
#  an instance of the class. They are defined using the @staticmethod decorator
# and do not have access to the instance (self) or class (cls) variables.
# Static methods are often used for utility functions that perform a specific task and do not require access to instance or class data.
# Static methods can be called on the class itself or on an instance of the class, but they do not have access to the instance or class variables.
class Math:
    def __init__(self , number):
        self.number = number

    @staticmethod
    def add(a , b ):
        return a + b      
    
    def show(self):
        print(f"The number is {self.number}")


m1 = Math(4)
m1.show()
print("THE SUM OF TWO NUMBER IS " ,  m1.add(5,6))

print("THE SUM OF TWO NUMBER IS " ,  Math.add(10,20))
