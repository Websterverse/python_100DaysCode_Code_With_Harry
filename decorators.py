#What is Decorators?
#Decorators are a powerful and elegant way to modify the behavior of functions or classes in Python. 
# They allow you to wrap another function or class, adding functionality before and after the wrapped function is called,
#  without modifying the original function's code.
# @decorator is a syntactic sugar in Python that allows you to apply a decorator to a function or method in a more concise and readable way.
# In this example, we have a decorator function called greet that takes another function fun as an argument.
def greet(fun):
    def gm():
        print("GOOD MORNING!! ☀️")
        fun()
        print("HAVE A NICE DAY!! 🌈")
    return gm    

@greet
def wish():
    print("WELCOME TO PYTHON DECORATORS!! 🎉")

wish()


