# How importing in python works:
# Importing in Python is the process of loading code from a Python module into the current script. 
# This allows us to use the functions and variables defined in the module in your current script, as well as any additional modules that the imported module may depend on.
# To import a module in Python, we use the import statement followed by the name of the module. 
# For example, to import the math module, which contains a variety of mathematical functions, we would use the following statement:
import math
# Once a module is imported, we can use any of the functions and variables defined in the module by using the dot notation. 
# For example, to use the sqrt function from the math module, we would write:
import math
result = math.sqrt(9)
print(result)                                  # Output: 3.0


# from keyword
# We can also import SPECIFIC FUNCTION OR VARIABLE from a module using the from keyword. 
# For example, to import only the sqrt function from the math module, WE would write:
from math import sqrt
result = sqrt(9)
print(result)                                  # Output: 3.0

# We can also import multiple functions or variables at once by separating them with a comma:
from math import sqrt, pi
result = sqrt(9)
print(result)                                  # Output: 3.0
print(pi)                                      # Output: 3.141592653589793
print(sqrt(16) * pi)                           # Output: 12.566370614359172


# importing everything:
# It's also possible to import all functions and variables from a module using the * wildcard. 
# However, this is generally not recommended as it can lead to confusion and make it harder to understand where specific functions and variables are coming from.
from math import *                             # '*' key imports everything in that module
result = sqrt(9)
print(result)                                  # Output: 3.0
print(pi)                                      # Output: 3.141592653589793


# The "as" keyword
# Python also allows us to rename imported modules using the 'as' keyword. 
# This can be useful if we want to use a shorter or more descriptive name for a module, or if we want to avoid naming conflicts with other modules or variables in your code.
import math as m
result = m.sqrt(9)
print(result)                                  # Output: 3.0
print(m.pi)                                    # Output: 3.141592653589793

from math import sqrt as s, pi as p
result = s(9)
print(result)                                  # Output: 3.0
print(p)                                       # Output: 3.141592653589793
print(s(16) * p)                               # Output: 12.566370614359172


# The dir function
# Python has a built-in function called 'dir' that we can use to view the names of all the functions and variables defined in a module. 
# This can be helpful for exploring and understanding the contents of a new module.
import math
print(dir(math))
# OUTPUT : ['__doc__', '__loader__', '__name__', '__package__', '__spec__', 'acos', 'acosh', 'asin', 'asinh', 'atan', 
# 'atan2', 'atanh', 'cbrt', 'ceil', 'comb', 'copysign', 'cos', 'cosh', 'degrees', 'dist', 
# 'e', 'erf', 'erfc', 'exp', 'exp2', 'expm1', 'fabs', 'factorial', 'floor', 
# 'fma', 'fmod', 'frexp', 'fsum', 'gamma', 'gcd', 'hypot', 'inf', 'isclose', 'isfinite', 
# 'isinf', 'isnan', 'isqrt', 'lcm', 'ldexp', 'lgamma', 'log', 'log10', 'log1p', 'log2', 
# 'modf', 'nan', 'nextafter', 'perm', 'pi', 'pow', 'prod', 'radians', 'remainder', 'sin', 
# 'sinh', 'sqrt', 'sumprod', 'tan', 'tanh', 'tau', 'trunc', 'ulp']
print(math.nan, type(math.nan))                #nan <class 'float'>
# This will output a list of all the names defined in the math module, including functions like sqrt and pi, as well as other variables and constants.


# In summary, the import statement in Python allows us to access the functions and variables defined in a module from within our current script. 
# We can import the entire module, specific functions or variables, or use the * wildcard to import everything. 
# We can also use the 'as' keyword to rename a module, and the 'dir' function to view the contents of a module.

# WE CAN ALSO IMPORT A VARIABLE, FUNCTION FROM ANY FILE IN OUR OWN COMPUTER FILES TOO.
# FOR THAT WE NEED TO USE THE 'from' KEYWORD
# Eg:
# from alpha import welcome, greeting
# this will import welcome and greeting function/variable from alpha file
# then we can use this as:
# alpha.welcome()

# Built-in, external and user-defined modules

# 1. Built-in / standard library modules
# Available with Python
# Examples:
# import math
# import random
# import os
# import datetime
# import statistics
# These are included in Python's standard library. We don't need to install them separately.


# 2. External modules
# Usually installed separately
# These are developed by other people or organizations.
# Examples:
# - numpy — numerical computing
# - pandas — data analysis
# - requests — HTTP requests
# - streamlit — web applications

# We can install packages using pip:
# pip install numpy
# Then:
# import numpy


# 3. User-defined modules
# Created by us
# These are Python files that we create ourselves.



