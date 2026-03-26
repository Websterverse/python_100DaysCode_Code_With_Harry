#What is a class method in Python?
#A class method is a method that is bound to the class and not the instance of the class.
# It can modify the class state that applies across all instances of the class, but it cannot modify the instance state.
# Class methods are defined using the @classmethod decorator and take the class as the first argument, conventionally named cls.


class   Employee:
    company = "Google" # class variable
    NoOfEmployees = 0 # class variable

    @classmethod
    def changeCompany(cls , newCompany):
        cls.company = newCompany


    def __init__(self,name,salary):
        self.name = name # instance variable
        self.salary = salary # instance variable
        Employee.NoOfEmployees +=1 # we can access the class variable using the class name and we

    def show(self):
        print(f"Employee Name: {self.name} , Salary: {self.salary}") 
        print("The number of Employees in the company is " , {Employee.NoOfEmployees})   

Emp1 = Employee('Kartik', 5000000)
Emp1.show()
print("The company name is " , Emp1.company) # google

Emp1.company = "Microsoft" # we access the class variable using the instance
print("The company name is " , Emp1.company) #output will be Microsoft

Employee.changeCompany("Amazon") # we can change the class variable using the class method
print("The company name is " , Emp1.company) #output will be microsoft
print("The company name is " , Employee.company) #output is Amazon

