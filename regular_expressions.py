# What are regular expressions, and how do you use them in 
# python

# A regular expression, or regex, is a pattern used to match a 
# sequence of characters in text.

# You have already used the in operator to check whether a 
# string contains an exact substring. But there are cases in 
# which you don't know the exact text you are looking for, only 
# its shape.

# Regular expressions let you describe patterns like these and 
# check whether a string matches them. They are commonly used 
# for validating input, searching through text, and extracting 
# pieces of information from strings.

# to use regular expressions you need to import the re module

# The simplest regex pattern is a literal pattern: a sequence 
# of characters that must appear exactly as written. For example, 
# the pattern 'cat' matches the letters c, a, and t, one after 
# the other.

# To look for a pattern inside a string, you can use the search 
# function from the re module. It takes the pattern as its first 
# argument and the string to search as its second argument

import re

sentence = 'The cat sat on the mat.'
print(re.search('cat', sentence))
# <re.Match object; span=(4, 7), match='cat'>