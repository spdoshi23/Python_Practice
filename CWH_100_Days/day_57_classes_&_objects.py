# Python Class and Objects
# A class is a blueprint or a template for creating objects, providing initial values for state (member variables or attributes), and implementations of behavior (member functions or methods). 
# The user-defined objects are created using the class keyword.

# Creating a Class:
class Details:
    name = "Rohan"
    age = 20

# Creating an Object:
# Object is the instance of the class used to access the properties of the class 
class Details:
    name = "Rohan"
    age = 20

obj1 = Details()
print(obj1.name)                                       #Rohan
print(obj1.age)                                        #20


# EXAMPLE:
class Person:
    name = "Harry"
    occupation = "Accoutant"
    networth = 10

a = Person()
print(a.name)                                          #Harry

a.name = "Shubham"
a.occupation = "Software Developer"
print(a.name, a.occupation)                            #Shubham Software Developer



# self parameter
# The self parameter is a reference to the current instance of the class, and is used to access variables that belongs to the class.
# It must be provided as the extra parameter inside the method definition.
# SELF = "VO OBJECT JISKE LIYE METHOD CALL KIYA JA RAHA HAI"

class Person:
    name = "Harry"
    occupation = "Accoutant"
    networth = 10
    def info(self):
        print(f"{self.name} is a {self.occupation}")

a = Person()
print(a.name)                                          #Harry
a.name = "Shubham"
a.occupation = "Software Developer"
print(a.name, a.occupation) 

b = Person()
b.name = "Trisha"
b.occupation = "HR"
  
a.info()                                               #Shubham is a Software Developer
b.info()                                               #Trisha is a HR










