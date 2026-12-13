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

# Using 'if not response' instead would treat both 'False' and 'None' alike
# The identity check distinguishes a negative answer from a missing answer.

### Checking for 'True' and 'False' ###

# you can also use identity to check specifically for the boolean objects:
response = False

print(response is True) # False
print(response is False) # True
print(response is not None) # True

# These checks ask whether 'response' is exactly 'True' 'False', or an 
# object other than 'None'. They do not simply test truthiness.

# for ordinary boolean flags, use direct truth tests such as: 'if is_ready'
# or 'if not is_ready'. Use 'is True' or 'is False' when you specifically 
# need to distinguish a boolean object from other possible values, as with 
# a response that can also be 'None'