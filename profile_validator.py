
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

# .upper() - converts all characters to uppercase.
name_badge = clean_name.upper()
print(f'Name badge: {name_badge}')

# .capitalize() - returns a new string with the first character as uppercase.
job_title = 'sOFTWARE ENGINEER'
clean_title = job_title.capitalize()
print(f'Job title: {clean_title}')

# find the username and print the email and username from clean data
at_pos = clean_email.find('@')
email_user = clean_email[:at_pos]
print(f'Email: {clean_email}')
print(f'Username: {email_user}')

# .replace(old, new) - replaces every occurrence of the substring old with
#                      another, new. Can be chained.
display_name = email_user.replace('.', ' ').title()
print(f'Display name: {display_name}')

# can also be used to remove unwanted characters
phone = '123-456-7890'
phone_clean = phone.replace('-', '')
print(f'Phone with dashes: {phone}')
print(f'Phone without dashes: {phone_clean}')

# .split(separator) - splits a string into a list of substrings at each
#                     occurrence of separator
# list - an ordered collection of values, written inside square brackets []
#        separated by commas.
full_address = '123 Main Street, Springfield, IL'
address_parts = full_address.split(', ')
print(f'Address parts: {address_parts}')

# .join(list) - the opposite of split() joins a list of strings into one
#               string using a separator.
rejoined = ' | '.join(address_parts)
print(f'Rejoined: {rejoined}')

# .startswith() - returns a boolean value, True if the string begins with 
#                 a given prefix, otherwise False.
employee_code = 'EMP-2024-SD'
starts_with_emp = employee_code.startswith('EMP')

# .endswith() - returns a boolean value, True if the string ends with 
#               a given suffix, otherwise False.
ends_with_com = clean_email.endswith('.com')

## Displaying full profile for Sarah Davis ##
print("\n------------Sarah Davis Verification--------------\n")

print(f'Code: {employee_code}')
print(f'Starts with EMP: {starts_with_emp}')
print(f'Clean email: {clean_email}')
print(f'Ends with .com: {ends_with_com}')

print("\n---------------------------------------------------\n")
# .isupper() - returns True if the string has at least one letter and
#              all of its letters are uppercase. Characters that are
#              not letters are ignored.
badge_is_upper = name_badge.isupper()
print(f'Badge is uppercase: {badge_is_upper}')

# .islower() - returns True if the string has at least one letter and all
#              of its letters are lowercase. Characters that are not
#              letters are ignored.
email_is_lower = clean_email.islower()
print(f'Email is lowercase: {email_is_lower}')

# .count(substring) - returns the number of non-overlapping occurrences of
#                     a substring in a string.
dot_count = clean_email.count('.')
dash_count = employee_code.count('-')

print(f'Dots in email: {dot_count}')
print(f'Dashes in code: {dash_count}')