# When more than one name refers to the same list

# Comparing Equal Lists and Aliases
# Two lists can contain equal values without being the same object. 
# Recall that == checks equality, while is checks identity:
spacer = '\n' + '-' * 70 + '\n'
items = ['milk']
equal_items = ['milk']
alias = items

print(spacer)
print('Compare items to equal_items:\t', items == equal_items) # True
print('Check if items is equal_tiems:\t', items is equal_items) # False
print('Check if items is alias:\t', items is alias) # True

# Each ['milk'] expression creates a separate list. However, 
# alias = items does not create a copy. It binds another name to 
# the existing list. We call this other name an alias.

print(spacer)
print('Changing the list through either name is visible to the other:\n'+
      'Notice how equal_items remains unchanged\n')

# add a new element to the alias of items.
alias.append('eggs')
print('items after appending to alias: ', items) # ['milk', 'eggs']
print('alias after appending:\t\t', alias) # ['milk', 'eggs']
print('equal_items after appending:\t', equal_items) # ['milk']

# Mutating a List through a Function Parameter
# Arguments are passed by assignment. A parameter is a local name initially 
# bound to the object supplied by the caller. Python does not automatically 
# copy that object.

# the function add_item has the parameter items and the caller's variable 
# groceries refers to the same list:
def add_item(items):
    items.append('eggs')

# replaces the original list for a new one.
def replace_items(items):
    items = ['bread']

groceries = ['milk']

# Calling append() mutates the shared list. The function has no return statement, 
# so it returns None, but the change to the list is still visible to the caller.

print(spacer)
print('Mutating a list through a function parameter:\n')
print('Original grocery list:\t\t', groceries)

add_item(groceries) # add item will update groceries to add eggs

print('Updated grocery list:\t\t', groceries)

# Reassigning the local parameter has a different effect:
replace_items(groceries) # does not replace the original list.

print('Grocery list after reassignment:', groceries) # will print ['milk', 'eggs']

# Returning a new list
# 
print(spacer)