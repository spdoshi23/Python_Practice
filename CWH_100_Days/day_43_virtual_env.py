# Virtual Environment

# A virtual environment is a tool used to isolate specific Python environments on a single machine, allowing to work on multiple projects with different dependencies and packages without conflicts.
# This can be especially useful when working on projects that have conflicting package versions or packages that are not compatible with each other.
# To create a virtual environment in Python, we can use the 'venv' module that comes with Python. 

# Here's an example of how to create a virtual environment and activate it:

# 1. Create a virtual environment
# python -m venv myenv

# 2. Activating the virtual environment
# myenv\Scripts\activate.bat
# myenv\Scripts\activate.ps1           -for powershell

# 3. Installing packages
# Once the virtual environment is activated, any packages that you install using pip will be installed in the virtual environment, rather than in the global Python environment.
# This allows us to have a separate set of packages for each project, without affecting the packages installed in the global environment.

# 4. Deactivate the virtual environment
# deactivate
# Once deactivated, we will no longer be using the virtual environment, and the (myenv) indicator will disappear from your terminal.


# The requirements.txt file
# In addition to creating and activating a virtual environment, it can be useful to create a requirements.txt file that lists the packages and their versions that your project depends on.
# This file can be used to easily install all the required packages in a new environment.

# Creating a requirements.txt file
# To create a requirements.txt file, you can use the pip freeze command, which outputs a list of installed packages and their versions.

# Output the list of installed packages and their versions to a file
# eg:
# pip freeze > requirements.txt

# Installing packages from requirements.txt
# To install the packages listed in the requirements.txt file, you can use the pip install command with the -r flag:
# eg:
# Install the packages listed in the requirements.txt file
# pip install -r requirements.txt

# Using a virtual environment and a requirements.txt file can help us manage the dependencies for your Python projects and ensure that your projects are portable and can be easily set up on a new machine.



# Command	                                  Purpose
# python -m venv myenv	                      Create environment
# Activate.ps1	                              Activate (PowerShell)
# deactivate	                              Deactivate
# pip install requests	                      Install package
# pip list	                                  List packages
# pip freeze	                              List packages with versions
# pip freeze > requirements.txt	              Save dependencies
# pip install -r requirements.txt	          Install saved dependencies
