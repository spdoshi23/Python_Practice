# Python Class Methods: Introduction
# In Python, classes are a way to define custom data types that can store data and define functions that can manipulate that data. 
# One type of function that can be defined within a class is called a "method." 

class Employee:
    company = "Apple"

    def show(self):
        print(f"The name is {self.name} and the company is {self.company}")

    def ChangeCompany(cls, newCompany):
        cls.company = newCompany

e1 = Employee()
e1.name = "Harry"
e1.show()                                    #The name is Harry and the company is Apple
e1.ChangeCompany("Tesla")
e1.show()                                    #The name is Harry and the company is Tesla            
print(Employee.company)                      #Apple

# the ChangeCompany function changes the company's name in instance but the class variable company remains same and it is not changed
# ChangeCompany(cls, newCompany), here, instead of 'cls' we can use any other variable. it just accecpts the argument


# A class method is a type of method that is bound to the class and not the instance of the class. 
# In other words, it operates on the class as a whole, rather than on a specific instance of the class. 
# Class methods are defined using the "@classmethod" decorator, followed by a function definition. 
# The first argument of the function is always "cls," which represents the class itself.

class Employee:
    company = "Apple"

    def show(self):
        print(f"The name is {self.name} and the company is {self.company}")

    @classmethod                             #now it will change the class variable
    def ChangeCompany(cls, newCompany):
        cls.company = newCompany

e1 = Employee()
e1.name = "Harry"
e1.show()                                    #The name is Harry and the company is Apple
e1.ChangeCompany("Tesla")
e1.show()                                    #The name is Harry and the company is Tesla            
print(Employee.company)                      #Tesla


# How to Use Python Class Methods
# To define a class method, we simply use the "@classmethod" decorator before the method definition. 
# The first argument of the method should always be "cls," which represents the class itself. 
# Here is an example of how to define a class method:

class ExampleClass:
    @classmethod
    def factory_method(cls, argument1, argument2):
        return cls(argument1, argument2)
# In this example, the "factory_method" is a class method that takes two arguments, "argument1" and "argument2." 
# It creates a new instance of the class "ExampleClass" using the "cls" keyword, and returns the new instance to the caller.

# It's important to note that class methods cannot modify the class in any way. 
# If we need to modify the class, we should use a class level variable instead.

# Conclusion
# Python class methods are a powerful tool for defining functions that operate on the class as a whole, rather than on a specific instance of the class. 
# They are useful for creating factory methods, alternative constructors, and other types of methods that operate at the class level. 















