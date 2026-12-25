class Employee:
    def __init__(self, name, salary):
        self.name = name 
        self.salary = salary

e1 = Employee("Harry", 12000)
print(e1.name)
print(e1.salary)
# here, as expected "harry" and 12000 will be printed. But, if sometimes we get input as in format of "Harry-12000" then we have to parse through the sring, here we can useclassmethod to do this.

string = "Harry-12000"
e2 = Employee(string.split("-")[0], string.split("-")[1])              #this is general method, not classmethod
print(e2.name)
print(e2.salary)

# using classmethod:
class Employee:
    def __init__(self, name, salary):
        self.name = name 
        self.salary = salary

    @classmethod
    def from_str(cls, string):
        name, salary = (string.split("-"))
        return cls(name, int(salary))

string = "John-14000"
e3 = Employee.from_str(string)
print(e3.name)
print(e3.salary)

# ALTERNATIVE CONSTRUCTORS ARE USED TO HANDLE DATA COMING IN PERTICULEAR FORMAT. for eg. data in format of "harry-12000"

# Class Methods as Alternative Constructors
# In object-oriented programming, the term "constructor" refers to a special type of method that is automatically executed when an object is created from a class. 
# The purpose of a constructor is to initialize the object's attributes, allowing the object to be fully functional and ready to use.

# However, there are times when we may want to create an object in a different way, or with different initial values, than what is provided by the default constructor. 
# This is where class methods can be used as alternative constructors.

# A class method belongs to the class rather than to an instance of the class. 
# One common use case for class methods as alternative constructors is when we want to create an object from data that is stored in a different format, such as a string or a dictionary. 
# For example, considering a class named "Person" that has two attributes: "name" and "age". The default constructor for the class might look like this:
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
# But what if we want to create a Person object from a string that contains the person's name and age, separated by a comma? We can define a class method named "from_string" to do this:
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def from_string(cls, string):
        name, age = string.split(',')
        return cls(name, int(age))
# Now we can create a Person object from a string like this:
person = Person.from_string("John Doe, 30")

# Another common use case for class methods as alternative constructors is when we want to create an object with a different set of default values than what is provided by the default constructor. 













