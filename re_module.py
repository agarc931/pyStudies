# What are some useful functions in the re module?

# match() - works like search but it only looks for the pattern
#   at the beginning of the string. returns a match object if
#   the start of the string matches the pattern, and None 
#   otherwise.

import re

print(re.match(r'\d+', '42 apples')) # returns match object
print(re.match(r'\d+', 'apples: 42')) # returns None

# fullmatch() - 