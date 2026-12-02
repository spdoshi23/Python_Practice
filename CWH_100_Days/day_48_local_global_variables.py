# local and global variables
# A variable is a named location in memory that stores a value. 
# In Python, we can assign values to variables using the assignment operator =. For example:
a = 5
b = "Hello, World!"

# A LOCAL variable is a variable that is defined within a function and is only accessible within that function. 
# It is created when the function is called and is destroyed when the function returns.

# On the other hand, a GLOBAL variable is a variable that is defined outside of a function and is accessible from within any function in our code.

# example:
x = 10                                                  # global variable
def my_function():
  y = 5                                                 # local variable
  print(y)
my_function()
print(x)
# print(y)                                              # this will cause an error because y is a local variable and is not accessible outside of the function
# In this example, we have a global variable x and a local variable y. 
# We can access the value of the global variable x from within the function, but we cannot access the value of the local variable y outside of the function.

# WE CAN ACCESS A GLOBAL VARIABLE EVEN INSIDE A FUNCTION BUT, A LOCAL VARIABLE CANT BE USED OUTSIDE THE FUNCTION IN WHICH IT IS DEGINFED


# IMPORTANT Eg:
k = 4                                                    
print(k)                                                 # 4
def hello():
  k = 5
  print(f"The LOCAL k is {k}")                           # The LOCAL k is 5
  print("Hello Shubham")
hello()
print(f"The GLOBAL k is {k}")                            # The GLOBAL k is 4


# The global keyword:
# if we want to modify a global variable from within a function, we can use global keyword

# The global keyword is used to declare that a variable is a global variable and should be accessed from the global scope. 
# eg:
p = 10                                                   # global variable
def my_function():
  global p
  p = 5                                                  # this will change the value of the global variable p
  q = 5                                                  # local variable
my_function()
print(p)                                                 # prints 5
# print(q)                                               # this will cause an error because y is a local variable and is not accessible outside of the function
# In this example, we used the global keyword to declare that we want to modify the global variable x from within the function. 
# As a result, the value of x is changed to 5.

# It's important to note that it's generally considered good practice to avoid modifying global variables from within functions, as it can lead to unexpected behavior and make your code harder to debug.



