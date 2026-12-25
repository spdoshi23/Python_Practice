# dir(), __dict__ and help() methods in python

# dir(), __dict__() and help() attribute/methods in python make it easy for us to understand how classes resolve various functions and executes code. 
# In Python, there are three built-in functions that are commonly used to get information about objects: dir(), dict, and help().

# The dir() method
# dir(): The dir() function returns a list of all the attributes and methods (including dunder methods) available for an object. 
# It is a useful tool for discovering what you can do with an object. Example:
x = [1, 2, 3]
print(dir(x))
# o/p] --> ['__add__', '__class__', '__class_getitem__', '__contains__', '__delattr__', '__delitem__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getitem__', '__getstate__', '__gt__', '__hash__', '__iadd__', '__imul__', '__init__', '__init_subclass__', '__iter__', '__le__', '__len__', '__lt__', '__mul__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__reversed__', '__rmul__', '__setattr__', '__setitem__', '__sizeof__', '__str__', '__subclasshook__', 'append', 'clear', 'copy', 'count', 'extend', 'index', 'insert', 'pop', 'remove', 'reverse', 'sort']


# The __dict__ attribute
# __dict__: The __dict__ attribute returns a dictionary representation of an object's attributes. 
# INSHORT, WHICHEVER THING THAT IS DEFINED AS 'self.' IS GIVEN IN A DICTIONARY
# It is a useful tool for introspection. Example:
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
p = Person("John", 30)
print(p.__dict__)                           #{'name': 'John', 'age': 30}


# The help() mehthod
# help(): The help() function is used to get help documentation for an object, including a description of its attributes and methods. 
# Example:
help(Person)
# o/p] -->
# Help on class Person in module __main__:                                                                                                                         

# class Person(builtins.object)
#  |  Person(name, age)
#  |
#  |  # The __dict__ attribute
#  |  # __dict__: The __dict__ attribute returns a dictionary representation of an object's attributes.
#  |  # INSHORT, WHICHEVER THING THAT IS DEFINED AS 'self.' IS GIVEN IN A DICTIONARY
#  |  # It is a useful tool for introspection. Example:
#  |                                                                                                                                                               
#  |  Methods defined here:
#  |
#  |  __init__(self, name, age)
#  |      Initialize self.  See help(type(self)) for accurate signature.
#  |
#  |  ----------------------------------------------------------------------
#  |  Data descriptors defined here:
#  |
#  |  __dict__
#  |      dictionary for instance variables
#  |
#  |  __weakref__
#  |      list of weak references to the object


# In conclusion, dir(), dict, and help() are useful built-in functions in Python that can be used to get information about objects. 
# They are valuable tools for introspection and discovery.







