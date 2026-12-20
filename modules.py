# What is the python standard library?
# A library is like a toolbox for developer. Instead of
# having to implement every single part of the code yourself
# from scratch, a library gives you pre-written and reusable
# code, like functions, classes, and data structures that
# you can use in your projects.

# How do we import a module?
# Use the import statement to import modules into your Python
# script. 

# Common modules: 
#   math - helpful functions for performing more complex math
#   random - generating random numbers
#   re - used for working with regular expressions
#   datetime - working with dates and times

# By importing them you gain access to the variables, constants
# functions, and classes defined in the modules.

# basic import statement
import math
# alias import statement
import random as r

# if you need to call a function from that module in your script
# you would use dot notation, with the name of the module
# followed by the name of the function.

print(math.sqrt(36))
print(r.randrange(5)) # selects a random number between 1-5

# different ways to import module elements
# If you only need one or two specific functions or classes
# use 'from' followed by the name of the module. then import
# followed by the name of the elements that you want to import

from math import radians, sin, cos

# Now you can call these functions directly in your code, 
# without the datetime module as prefix.

# to find the sine and cosine of a specific angle initially
# expressed in degrees, we casn call the radians function
# to convert it to radians.
angle_degrees = 40
angle_radians = radians(angle_degrees)

sine_value = sin(angle_radians)
cos_value = cos(angle_radians)

print(sine_value) # 0.6427876096865393
print(cos_value)  # 0.766044443118978

# This is helpful but can result in naming conflicts if you 
# aslready have functions or variables with the same name
# defined in the script itself.

# you can add a * to import everything that the module makes
# public, but you want to import it so that you dont need to 
# use the name of the module as a prefix.

from math import *
print(sqrt(36))  # 6.0
print(pow(5, 2)) # 25.0
print(exp(1))    # 2.718281828459045

# This is generally discouraged because it can lead to 
# namespace collisions, and make it harder to know where 
# certain names aree coming from.

# Import statements work exactly the same for functions
# classes, constants, variables, and any other elements

# constant in the math module, the number pi
print(math.pi)

# An example of a clas from the datetime module. We create a 
# date object to a variable and access the day, month, and year
# individually using dot notation

import datetime
birthday = datetime.date(2006, 9, 16)
print(birthday.day)
print(birthday.month)
print(birthday.year)

# The if __name__ == '__main__' idiom
# __name__ is a special built-in variable in python.

# when a python file is executed directly, Python sets the
# value of this variable to the string '__main__'

# If the python file is imported as a module into another 
# python script, the value of the __name__ variable is set to
# the name of that module (usually the file name without .py)

# This is why you'll often find this conditional in Python
# scripts. It contains the code that you want to run only
# if the Python script is running as the main program
if __name__ == '__main__':
    pass

# if the script is imported as a module, the code within that
# block doesnt run.

# It allows Python scripts to have two purposes. They can be
# run directly to execute their main logic, or they can be
# imported into another module without executing their main
# logic.