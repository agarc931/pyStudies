# How do special sequences and quantifiers work in 
# regular expressions?

# Regular expressions can contain special sequences made of a 
# backslash (\) followed by a character. These sequences have a 
# special meaning. Here are some of the most common ones:
#   \d - matches any decimal digit, including 0 to 9
#   \w - matches any word character: letters, digits, and the 
#        underscore _
#   \s - matches any whitespace character, such as a space, a
#        tab, or a new line.
#   \D, \W, and \S match the opposite of their lowercase 
#   versions. \D matches any character that is not a digit.

# Python strings also use backslashes, to write escape 
# sequences like \n (a new line) or \t (a tab)

print('Tab:\tdone') # Tab:  done

# This means that a backslash in a regular Python string might 
# be interpreted by Python before the re module ever sees it. 
# Depending on the character that follows, that can change your 
# pattern or make Python display a warning.

# To avoid this you can use a raw string. You create a raw string
# by adding the letter r or R before the opening quote.

print(r'Tab:\tdone') # Tab:\tdone

# For this reason, it's good practice to always write regex 
# patterns as raw strings:
import re

room = 'Room 42B'
print(re.search(r'\d', room))
# <re.Match object; span=(5, 6), match='4'>

# Notice that re.search returns the first match it finds. Here, 
# \d matches a single digit, so the match is only 4.

# Quantifiers specify how many times the preceding character or
# sequence can be repeated. The + quantifier matches the 
# preceeding character one or more times.

# while \d matches a single digit, \d+ matches one or more 
# digits in a row:

print(re.search(r'\d+', room))
# <re.Match object; span=(5, 7), match='42'>

# other common quantifiers
#   * matches the preceding character zero or more times
#   ? matches the preceding character zero or one time, optional
#   {n} matches the preceding character exactly n times
#   {n,m} matches the preceding character from n to m times

print(re.search(r'go*al', 'What a goooal!'))
# <re.Match object; span=(7, 13), match='goooal'>

print(re.search(r'colou?r', 'My favorite color is blue'))
# <re.Match object; span=(12, 17), match='color'>

print(re.search(r'\d{4}', 'Room 42, built in 1987'))
# <re.Match object; span=(18, 22), match='1987'>

# You can combine literal characters, special sequences, and 
# quantifiers in the same pattern. 

# For example, the pattern r'\d+ items' matches one or more 
# digits, followed by a space and the word items. You can also 
# combine it with the re.IGNORECASE flag so that the letters 
# can be either lowercase or uppercase:

cart = 'You have 3 ITEMS in your cart.'
print(re.search(r'\d+ items', cart, re.IGNORECASE))
# <re.Match object; span=(9, 16), match='3 ITEMS'>