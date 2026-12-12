# f-string let yoou control how a number is displayed, without changing the
# original value, so you can keep using it in calculations.

# Format specifications #
# f"{value:.2f}"   Displays value with exactly 2 digits after the decimal
#                  point

# Inside the braces each character has a specific role:
# The colon ':' introduces the format specification
# The .2 selects two decimal places
# The f selects fixated-point presentation, which displays the nuumber in
# decimal notation.

value = 12.5
print(f'{value:.2f}') # 12.50
print(value) # 12.5

# the value stored in the variable remains the same we just altered the 
# format when printing it.

# Formatting with an F-String Produces a String #
