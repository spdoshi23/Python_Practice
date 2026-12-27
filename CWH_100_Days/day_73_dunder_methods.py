# MAGIC METHODS / DUNDER METHODS IN PYTHON

# 1. DUNDER METHODS
#
# Magic methods, also called dunder methods, are special methods whose names begin and end with double underscores.
# They allow us to customize how objects of our classes behave when we use Python's built-in functions, operators and syntax.
# Python automatically invokes these methods when we perform their corresponding operations.
#
# Examples:
# print(obj)  -> __str__()
# len(obj)    -> __len__()
# obj()       -> __call__()
# obj1 + obj2 -> __add__()
#
# 2. __init__() METHOD

# __init__() is automatically invoked when a new object is initialized.
# It is used to initialize an object's attributes.
#
# NOTE: __init__() is technically an initializer, not the actual constructor. 
# __new__() creates the object.

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

e1 = Employee("Rahul", 50000)
print(e1.name)
print(e1.salary)
# OUTPUT:
# Rahul
# 50000

# 3. __str__() METHOD

# __str__() defines the user-friendly string representation of an object.
# It is automatically invoked when we use print(obj) or str(obj).
# It must RETURN a string.
class Employee:
    def __init__(self, name):
        self.name = name
    def __str__(self):
        return f"Employee name: {self.name}"

e1 = Employee("Rahul")
print(e1)
# OUTPUT:
# Employee name: Rahul

# 4. __repr__() METHOD

# __repr__() defines the developer-friendly representation of an object.
# It is especially useful for debugging.
# Ideally, it should provide an unambiguous representation that can help recreate the object.

# DIFFERENCE:
# __str__()  -> User-friendly representation.
# __repr__() -> Developer-friendly representation.
# If __str__() is not defined, Python falls back to __repr__()
# when converting an object to a string.
class Employee:
    def __init__(self, name):
        self.name = name
    def __str__(self):
        return f"Employee: {self.name}"
    def __repr__(self):
        return f"Employee('{self.name}')"

e1 = Employee("Rahul")
print(str(e1))
print(repr(e1))
# OUTPUT:
# Employee: Rahul
# Employee('Rahul')

# 5. __len__() METHOD

# __len__() allows us to use the built-in len() function on objects of our custom classes.
# It must return a non-negative integer.
class Team:
    def __init__(self, members):
        self.members = members
    def __len__(self):
        return len(self.members)

t1 = Team(["Rahul", "Aman", "Karan"])
print(len(t1))
# OUTPUT:
# 3

# 6. __call__() METHOD

# Normally, functions are callable, but ordinary objects are not callable.
# By defining __call__(), we can make an object behave like a function.
# obj() automatically invokes obj.__call__().
class Employee:
    def __init__(self, name):
        self.name = name
    def __call__(self):
        print(f"Hello, I am {self.name}")


e1 = Employee("Rahul")
e1()
# OUTPUT:
# Hello, I am Rahul

# 7. __add__() METHOD

# __add__() allows us to customize the behaviour of the addition (+) operator for our custom objects.
# obj1 + obj2 automatically invokes obj1.__add__(obj2).
class Number:
    def __init__(self, value):
        self.value = value
    def __add__(self, other):
        return self.value + other.value

n1 = Number(10)
n2 = Number(20)
print(n1 + n2)
# OUTPUT:
# 30

# 8. __eq__() METHOD

# __eq__() allows us to customize how two objects are compared using the equality operator (==).
# obj1 == obj2 automatically invokes obj1.__eq__(obj2).
class Employee:
    def __init__(self, name):
        self.name = name
    def __eq__(self, other):
        if not isinstance(other, Employee):
            return NotImplemented
        return self.name == other.name

e1 = Employee("Rahul")
e2 = Employee("Rahul")
e3 = Employee("Aman")
print(e1 == e2)
print(e1 == e3)
# OUTPUT:
# True
# False

# 9. __getitem__() METHOD

# __getitem__() allows us to access elements of our custom objects using square brackets ([]).
# obj[index] automatically invokes obj.__getitem__(index).
class Team:
    def __init__(self, members):
        self.members = members
    def __getitem__(self, index):
        return self.members[index]

t1 = Team(["Rahul", "Aman", "Karan"])
print(t1[0])
print(t1[1])
# OUTPUT:
# Rahul
# Aman

# 10. __iter__() METHOD

# __iter__() allows an object to be iterable.
# It should return an iterator.
# This allows us to use our custom objects in a for loop.
class Team:
    def __init__(self, members):
        self.members = members
    def __iter__(self):
        return iter(self.members)

t1 = Team(["Rahul", "Aman", "Karan"])
for member in t1:
    print(member)
# OUTPUT:
# Rahul
# Aman
# Karan

# 11. __bool__() METHOD

# __bool__() allows us to customize whether an object should be considered True or False.
# It must return either True or False.
class Employee:
    def __init__(self, salary):
        self.salary = salary
    def __bool__(self):
        return self.salary > 0

e1 = Employee(50000)
e2 = Employee(0)
print(bool(e1))
print(bool(e2))
# OUTPUT:
# True
# False

# 12. QUICK REFERENCE

# __init__()    -> Initializes an object.
# __str__()     -> User-friendly string representation.
# __repr__()    -> Developer-friendly representation.
# __len__()     -> Defines the length of an object.
# __call__()    -> Makes an object callable.
# __add__()     -> Customizes the + operator.
# __eq__()      -> Customizes the == operator.
# __getitem__() -> Allows indexing using [].
# __iter__()    -> Makes an object iterable.
# __bool__()    -> Defines the truth value of an object.

# FINAL TAKEAWAY

# Dunder methods allow us to customize how objects of our classes behave with Python's built-in functions and operators.
#
# We define these methods once, and Python automatically invokes them whenever the corresponding operation is used.
