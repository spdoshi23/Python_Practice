class Vector:
    def __init__(self, i, j, k):
        self.i = i 
        self.j = j
        self.k = k

    def __str__(self):
        return f"{self.i}i + {self.j}j + {self.k}k"

    def __add__(self, other):
        return f"{self.i + other.i}i + {self.j + other.j}j + {self.k + other.k}k"

v1 = Vector(3, 5, 6)    
print(v1)
v2 = Vector(1, 2, 9)
print(v2)

print(v1 + v2)
print(type(v1 + v2))                                 #<class 'str'>
# So, to not get it as a string and to get it as vector we should write it as : return Vector(self.i + other.i, self.j + other.j, self.k + other.k)   this will return a newly created vector object\


# Operator Overloading in Python

# Operator Overloading is a feature in Python that allows developers to redefine the behavior of mathematical and comparison operators for custom data types. 
# This means that we can use the standard mathematical operators (+, -, *, /, etc.) and comparison operators (>, <, ==, etc.) in our own classes, just as we would for built-in data types like int, float, and str.

# Why do we need operator overloading?
# Operator overloading allows us to create more readable and intuitive code. 
# For instance, consider a custom class that represents a point in 2D space. 
# We could define a method called 'add' to add two points together, but using the + operator makes the code more concise and readable:
class Point:
    def __init__(self, x, y):
        self.x  = x
        self.y = y
    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)
p1 = Point(1, 2)
p2 = Point(3, 4)
p3 = p1 + p2
print(p3.x, p3.y)                                    #4, 6


# How to overload an operator in Python?
# We can overload an operator in Python by defining special methods in our class. 
# These methods are identified by their names, which start and end with double underscores (__). 
# Here are some of the most commonly overloaded operators and their corresponding special methods:

# + : __add__
# - : __sub__
# * : __mul__
# / : __truediv__
# < : __lt__
# > : __gt__
# == : __eq__

# It's important to note that operator overloading is not limited to the built-in operators, we can overload any user-defined operator as well.

# Conclusion
# Operator overloading is a powerful feature in Python that allows us to create more readable and intuitive code. 
# By redefining the behavior of mathematical and comparison operators for custom data types, we can write code that is both concise and expressive. 
# However, it's important to use operator overloading wisely, as overloading the wrong operator or using it inappropriately can lead to confusing or unexpected behavior.


