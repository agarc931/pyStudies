# f-string let yoou control how a number is displayed, without changing the
# original value, so you can keep using it in calculations.

### Format specifications ###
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

value = 12.3456
print(f'{value:.2f}') # 12.35
print(value) # 12.3456

# notice how the value was rounded up to fit the desired format.

### Formatting with an F-String Produces a String ###
value = 12.3456
display = f"{value:.2f}" #by saving it as an f-string

print(display) # 12.35
print(value) # 12.3456

print(type(display)) # <class 'str'>
print(type(value)) # <class 'float'>

# can be saved as an f-string separately and still use the original number
# in calculations

### How round() Differs from F-String Formatting ###
# round() gives you a numeric resuilt you can use in further calculations.
# printing that result uses Python's usual number display, so trailing zeros
# are not guaranteed.
value = 12.5

rounded_value = round(value, 2)
formatted_value = f"{value:.2f}"

print(rounded_value) # 12.5
print(formatted_value) # 12.50

### Formatting Doesn't Change the Underlying Value ###
# Decimal numbers can only be approximated as floats. Their sum can look 
# surprising when printed directly.
total = 0.1 + 0.2

print(total) # 0.30000000000000004
print(f"{total:.2f}") # 0.30

# The f-string rounds the sum for display. Any calculation that uses total
# still uses the same floating-point value.