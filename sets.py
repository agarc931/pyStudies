# What's a set?
# They dont store duplicate values. If you try to add a 
# duplicate value to a set, only one of them will be stored.

# Mutable, unordered. elements are not stored in any specific
# order, so you cannot use indices or keys to access them.

# sets can contain numbers, strings, and tuples of numbers
# and strings. It cannot store lists, dictionaries or tuples 
# containing lists.

# They support mathematical set operations, including union,
# intersection, difference, and symmeric difference.

# Creating a set:
my_set = {1,2,3,4,5}
print(f'Original set: {my_set}')

# if you ever need to define an empty set, you must use the
# set() function. If you juist write empty curl braces, like
# {} Python will create a dictionary.

my_set2 = set()

# Adding elements to a set
# You can add an element to a set with add() method, and pass
# in the new element as argument

my_set.add(6)
print(f'Set with add(6): {my_set}')

# if you try to add an element that is already in the set,
# only one ionstance will be kept.

my_set.add(5)
print(f'Trying to add 5 again: {my_set}')

# removing elements from a set
# remove() or discard() and pass in the element you wish to 
# remove as an argument. 

# remove() method will raise a KeyError if the element is not
# found, while the discard() method will not.

my_set.remove(4)
# my_set.discard(4) ->  will raise KeyError
print(f'Removing 4 from the set: {my_set}')

# clear() - removes all the elemends from the set
my_set.clear()
print(f'Cleared set: {my_set}')

# Comparing sets:
my_set = {1,2,3,4,5}
my_set2 = {2,3,4,6}

# issubset() - check if a set is a subset of another set.
# issuperset() - check if a set is a superset of another set.

# check if my_set2 is a subset of my_set. (should be false)
# because not all the elements of my_set2 are in my_set
print(f'Is my_set a subset of myset_2? {my_set2.issubset(my_set)}')

# check if my_set2 is a superset of my_set (should be false)
# because not all the elements of my_set 2 are in my_set
print(f'Is my_set a superset of my_set2? {my_set2.issuperset(my_set)}')

# isdisjoint() - checks if two sets are disjoint, which means 
# they DONT have any elements in common. 
print(f'Check if my_set is disjoint from my_set2: {my_set.isdisjoint(my_set2)}')
# false because they have elements in common

# using set operators
# The union operator | returns a new set with all the elements
# in both sets.
print(f'Union of my_set and my_set2: {my_set | my_set2}') # {1,2,3,4,5,6}

# intersection operator & returns a new set with only the elements
# that thee sets have in common
print(f'Intersection of my_set and my_set2: {my_set & my_set2}') # {2,3,4}

# difference operator (-) returns a new set with the elements
# that the first set that are not in the other sets.
print(f'Difference of my_set and my_set2: {my_set - my_set2}') # {1,5}

# The symmetric difference operator ^ returns a new set with 
# the elements that are either in the first or second set, but
# not both. 
print(f'Symmetric difference of my_set and my_set2: {my_set ^ my_set2}') # {1,5,6}

# Each one of these operators also has its corresponding compound
# assignment operator if you add the equal sign next to it.
# |= &= -= ^=
# These operators automatically assign the resulting set to the
# first set in the expression.

my_set -= my_set2
print(f'Compounding the difference between my_set and my_set2: {my_set}') 
# my_set is now {1,5}

# checking if an element is in a set
# 'in' operator, see below:
print(f'Is the number 5 in my_set? {5 in my_set}') # true