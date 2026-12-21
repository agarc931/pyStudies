# What are some useful functions in the re module?

# match() - works like search but it only looks for the pattern
#   at the beginning of the string. returns a match object if
#   the start of the string matches the pattern, and None 
#   otherwise.

import re

print(re.match(r'\d+', '42 apples')) # returns match object
print(re.match(r'\d+', 'apples: 42')) # returns None

# fullmatch() - returns a match object only when the pattern matches 
# the entire string, and None otherwise

print(re.fullmatch(r'\d+:\d+', '10:30pm')) # None

print(re.fullmatch(r'\d+:\d+', '10:30'))
# <re.Match object; span=(0, 5), match='10:30'>

# findall() - returns a list of strings with all the matches it finds.
#   if there are no matches, findall returns an empty list

menu = 'Coffee costs 3 dollars, tea costs 2, and cake costs 5.'
print(re.findall(r'\d+', menu)) # ['3', '2', '5']
print(re.findall(r'\d+', 'No numbers here')) # []

# sub() - 
