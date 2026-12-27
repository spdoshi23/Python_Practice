# Method Overriding in Python

# Method overriding is a powerful feature in object-oriented programming that allows us to redefine a method in a derived class. 
# The method in the derived class is said to override the method in the base class. 
# When we create an instance of the derived class and call the overridden method, the version of the method in the derived class is executed, rather than the version in the base class.

# In Python, method overriding is a way to customize the behavior of a class based on its specific needs. 

class Shape:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def area(self):
        return self.x * self.y

rec = Shape(3, 5)
print(rec.area())                                    #15
# In this base class, the area method is defined, but does not have any implementation. 
# If we want to create a derived class that represents a circle, we can override the area method and provide an implementation that calculates the area of a circle:
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * (self.radius ** 2)

cir = Circle(5)
print(cir.area())

# In this example, the Circle class overrides the area method, and calls the base class method using the super function. 
# This allows us to extend the behavior of the base class method, while still maintaining its original behavior.

# In conclusion, method overriding is a powerful feature in Python that allows us to customize the behavior of a class based on its specific needs. 
# By using method overriding, we can create more robust and reliable code, and ensure that your classes behave in the way that we need them to. 
# Additionally, by using the super function, we can extend the behavior of a base class method, rather than replace it, giving us even greater flexibility and control over the behavior of our classes.




