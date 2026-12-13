# Building a small app that creates a number pattern:

# Objective fulfill the user stories below and get all the tests to pass 
# to complete the lab.

## User Stories ##

# 1 .You should define a function named number_pattern that takes a 
# single parameter n (representing a positive integer).

# 2. number_pattern should use a for loop.

# 3. number_pattern(n) should return a string containing all integers 
# from 1 through n, inclusive, separated by spaces. For example, 
# number_pattern(4) should return the string 1 2 3 4.

# 4. If the argument passed to the function is not an integer value, 
# the function should return Argument must be an integer value.

# 5. If the argument passed to the function is less than 1, the function 
# should return Argument must be an integer greater than 0.

def number_pattern(n):
    if not isinstance(n, int) or isinstance(n, bool):
        return "Argument must be an integer value."
    if n < 1:
        return "Argument must be an integer greater than 0."
    
    numbers = []
    for i in range(1, n + 1):
        numbers.append(str(i))
        
    return " ".join(numbers)

# testing 
print(number_pattern(4)) # 1 2 3 4
print(number_pattern(12)) # 1 2 3 4 5 6 7 8 9 10 11 12
print(number_pattern(-1))
print(number_pattern(0.5))