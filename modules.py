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

