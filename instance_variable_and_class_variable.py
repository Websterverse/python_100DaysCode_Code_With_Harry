# Instance variables are variables that are defined inside a class and are specific to an instance of that class.
# They are created using the self keyword and can be accessed and modified using the instance of the class.
# Class variables, on the other hand, are variables that are shared among all instances of a
# class. They are defined outside of any method and are accessed using the class name or an instance of the class.
#Example of instance variable and class variable

class   Employee:
    company = "Google" # class variable
    NoOfEmployees = 0 # class variable
    def __init__(self,name,salary):
        self.name = name # instance variable
        self.salary = salary # instance variable
        Employee.NoOfEmployees +=1 # we can access the class variable using the class name and we

    def show(self):
        print(f"Employee Name: {self.name} , Salary: {self.salary}") 
        print("The number of Employees in the company is " , {Employee.NoOfEmployees})   

Emp1 = Employee('Kartik', 5000000)
Emp1.show()
print(Emp1.company)
Emp1.name = "rohit kumar"
Emp1.company = "Microsoft" # we access the class variable using the instance but it will create a new instance variable with the same name and it will not change the value of the class variable
Emp1.show()
print(Emp1.company)

Emp2 = Employee('Rahul', 3000000)
Emp2.show()
print(Emp2.company)


print(Employee.company)
Employee.company = "Amazon" # we can change the value of the class variable using the class name
print(Employee.company)
print(Emp1.company)
print(Emp2.company)
