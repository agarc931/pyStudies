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

# sub() - replaces every match of a pattern with another string
#    returns a new string
message = 'My phone number is 555 0123'
print(re.sub(r'\d', '*', message))
# My phone number is *** ****

# also has 2 optional parameters : count and flags
# count - limits how many matches get replaced
message = 'My phone number is 555 0123'
print(re.sub(r'\d', '*', message, count=3))
# My phone number is *** 0123

# flags - such as re.IGNORECASE
sentence = 'Cat and cat'
print(re.sub('cat', 'dog', sentence, flags=re.IGNORECASE))
# dog and dog

# Always pass count and flags as keyword arguments. If you pass 
# re.IGNORECASE as the fourth positional argument, Python will 
# treat it as the value of count instead.
