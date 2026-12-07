# 'is' vs '==' in Python

# is compares exact location of object in memory. == compares values.

# In Python, is and == are both comparison operators that can be used to check if two values are equal. 
# However, there are some important differences between the two.
# The 'is' operator compares the identity of two objects, while the == operator compares the values of the objects. 
# This means that 'is' will only return True if the objects being compared are the exact same object in memory, while == will return True if the objects have the same value.

# For eg:
a = 4
b = "4"
print(a is b)                                  # False, exact location of object in memory
print(a == b)                                  # False, value

# For example:
a = [1, 2, 3]
b = [1, 2, 3]

print(a == b)                                  # True, values are same
print(a is b)                                  # False, lacations are different (a and b
# In this case, a and b are two separate lists that have the same values, so == returns True. 
# However, a and b are not the same object in memory, so is returns False.

# IMPORTANT:
# One important thing to note is that, in Python, strings and integers are immutable, which means that once they are created, their value cannot be changed. 
# This means that, for STRINGS and INTEGERS, is and == will always return the same result:

a = "hello"
b = "hello"
print(a == b)                                 # True
print(a is b)                                 # True

a = 5
b = 5
print(a == b)                                 # True
print(a is b)                                 # True
# IN ABOVE 2 EXAMPLES, == AND 'IS' BOTH GIVE SAME OUTPUT BCZ, '5' IS CONSTANT AND IT CANNOT BE CHANGED. SO, PYTHON WONT WASTE A MEMEORY LOCATION AND a AND b BOTH POINT TOWARDS SAME LOCATION
# SAME WITH 'STRING' AND 'TUPLES' AND 'NONE'

# In these cases, a and b are both pointing to the same object in memory, so is and == both return True.


# For mutable objects such as lists and dictionaries, is and == can behave differently.
# In general, we should use == when you want to compare the values of two objects, and use 'is' when we want to check if two objects are the same object in memory.