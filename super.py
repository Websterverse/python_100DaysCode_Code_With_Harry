# n Python OOP, super() is used to call methods from a parent (base) class inside a child (derived) class.

# It’s especially useful in inheritance 
# super() gives you access to the parent class methods without directly naming the parent.

class Parent:
    def parent_method(self):
        print("This is the parent method.")

class Child(Parent):
    def child_method(self):
        print("This is the child method.")
        super().parent_method()

    def parent_method(self):
        print("COPY of parent in child class")


child1 = Child()
child1.child_method()
child1.parent_method()


# super in constructor 

class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

class Manager(Employee):
    def __init__(self,name,salary, department):
        super().__init__(name,salary)
        self.department = department    


emp1 = Employee('KARTIK', 1000000)
print(emp1.name)
print(emp1.salary)  

manager1 = Manager('Rohit kumar' , 2000000 , 'IT')
print(manager1.name)
print(manager1.salary)
print(manager1.department)      

