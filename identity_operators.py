### How Do iderntity operators work ###

# Identity operators check whether two operands refer to the same object
# in memory, rather than just comparing their values.

# the 'is' operator - returns true if they do, and false if otherwise
# the 'is not' operator - returns the opposite result

# Identity differs from equality. == and != compare values, while 'is'
# and 'is not' compare object identity. 

# Use equality operators when comparing number or string values.

# 'None' - represents the abscence of a value. It is the only value 
# of the 'NoneType' data type.

# Three objects you can check with identity operators are 'None' 'True'
# and 'False'

# Each is a singleton, meaning there is exactly one object for each.

### Checking for 'None' ###
response = None

print(response is None) # True
print(response is not None) # False

# 'None' is falsy, but it is not the same object as 'False'
# A response could be 'True' for yes, 'False' for no, or 'None' if
# no answer has been given:
response = False

if response is None:
    print('No answer yet')
else:
    print('An answer was given') # An answer was given

