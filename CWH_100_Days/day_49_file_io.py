# Python provides several ways to manipulate files. 

# Opening a File:
# To perform any operations on a file, we must first open it. 
# Python provides the open() function to open a file. 
# It takes two arguments: the name of the file and the mode in which the file should be opened. 
# The mode can be 'r' for reading, 'w' for writing, or 'a' for appending.

# example
f = open('CWH_100_Days/day_49_file1.txt', 'r') #It is in read mode so we can print what is written in the file, in 'w' mode it will show error
print(f)                                      #<_io.TextIOWrapper name='CWH_100_Days/day_49_file.txt' mode='r' encoding='cp1252'>

# By default, the open() function returns a file object that can be used to read from or write to the file, depending on the mode.

text = f.read()
print(text)                                   #Hey Shubham an awesome man!
f.close()



# Modes in file-
# There are various modes in which we can open files.
# 1. read (r): This mode opens the file for reading only and gives an error if the file does not exist. 
#              This is the default mode if no mode is passed as a parameter.

# 2. write (w): This mode opens the file for writing only and creates a new file if the file does not exist.

# 3. append (a): This mode opens the file for appending only and creates a new file if the file does not exist.

# 4. create (x): This mode creates a file and gives an error if the file already exists.

# 5. text (t): Apart from these modes we also need to specify how the file must be handled. 
#              't' mode is used to handle text files. 
#              't' refers to the text mode. 
#               There is no difference between 'r' and 'rt' or 'w' and 'wt' since text mode is the default. 
#               The default mode is 'r' (open for reading text, synonym of 'rt' ).

# 6. binary (b): used to handle binary files (images, pdfs, etc)


# Reading from a File
# Once we have a file object, we can use various methods to read from the file.
# The read() method reads the entire contents of the file and returns it as a string.

f = open('CWH_100_Days/day_49_file1.txt', 'r') 
text = f.read()
print(text)                                   #Hey Shubham an awesome man!
f.close()


# Writing to a File
# To write to a file, we first need to open it in write mode.
f = open('CWH_100_Days/day_49_file2.txt', 'w') 
# We can then use the write() method to write to the file.
f.write('Hello, world!')

# KEEP IN MIND: that writing to a file will OVERWRITE its contents. If we want to append to a file instead of overwriting it, we can open it in append mode.
f = open('CWH_100_Days/day_49_file1.txt', 'a')      #appending
f.write("\nHello World!")


# Closing a File
# It is important to close a file after we are done with it. 
# This releases the resources used by the file and allows other programs to access it.
# To close a file, you can use the close() method.
# f = open('myfile.txt', 'r')
# ... do something with the file
# f.close()


# The 'with' statement
# Alternatively, we can use the 'with' statement to automatically 'close the file' after we are done with it
with open('CWH_100_Days/day_49_file1.txt', 'r') as f:
    # ... do something with the file
    text = f.read()
    print(text)
