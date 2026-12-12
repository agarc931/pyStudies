
# How to use f strings

email = 'alice.johnson@company.com'
print(f'Email: {email}')

# using the .find() method on strings.
# .find() - returns an integer, it being the position of a given character
#           in a string. If not found it returns -1

at_position = email.find('@')
print(f'Position of @: {at_position}')

# slicing - treating a string as an array by calling specific positions
#           as indexes, see example below

username = email[:at_position]     # slicing
print(f'Username: {username}')

# 'in' keyword - returns a boolean. Used to check if a substring exists
#                inside a srtring.

has_at = '@' in email
print(f'Has @ symbol: {has_at}')

has_com = '.com' in email
print(f'Has .com: {has_com}')

# Handling messy names and weird data
messy_name = '  sARaH dAVis  '
print(f'Original name: \'{messy_name}\'')

# using the .title() and .strip() methods
# .title() - capitalizes the first letter of each word.
# .strip() - removes whitespace from both ends of a string.
# Methods can be chained to do both actions at the same time. Keep in mind
# they operate based on the result of the previous call. 

clean_name = messy_name.strip().title()
print(f"Cleaned name: '{clean_name}'")

# .lower() - converts all characters in a string to lowercase.
messy_email = '  SARAH.DAVIS@COMPANY.COM  '
clean_email = messy_email.strip().lower()

print(f"Original email: '{messy_email}'")
print(f"Cleaned email: '{clean_email}'")