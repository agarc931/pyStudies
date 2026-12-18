# Dictionaries - built-in data structures that store collections of key-value pairs
# you use a key to find its corresponding value.
# should use dictionaries when you need to associate values to unique keys.
# Each key must be unique within the dictionary. Strings are commonly used
# Keys can also be tuples ot strings and numbers.
# values can be repeated.
# You don't necessarily need to assign the dictionary to a variable, but it's 
# very common to do this to keep it in memory and use it later in the code.

# example
dictionary = {
    'key1': 'value1',
    'key2': 'value2'
}

# creating a dictionary
pizza = {
    'name': 'Margherita Pizza',
    'price': 8.9,
    'calories_per_slice': 250,
    'toppings': ['mozzarella', 'basil']
}

# The dictionary is assigned to the pizza variable. 
# It has four key-value pairs: name, price, calories_per_slice, and toppings
# another alternative would be using the dict() constructor. 
# This builds a dictionary from a sequence of key-value pairs

pizza = dict([('name', 'Margherita Pizza'), ('price', 8.9), ('calories_per_slice', 250), ('toppings', ['mozzarella', 'basil'])])

## Accessing Dictionary Values
# You can use bracket notation passing the key you want to access within the square
# brackets.

pizza['name']    # will access 'Margherita Pizza'

## Updating Dictionary values
# Just need to add the assignment operator, followed by the new value.
# If the key does't exist in the dictionary, a new key-value pair will be created.

pizza['tax'] = 0.20    # there's a new key called tax with a float value
pizza['name'] = 'Margherita'  # now the value of the 'name' key has been updated.

## dictionary methods
# get() - retrieves the value associated with a key. Similar to the bracket notation.
# dictionary.get(key, default)

pizza.get('toppings',[])    # # ['mozzarella', 'basil']

# if the toppings key doesn't exist, it will return an empty list, which is the default 
# value that we are passing here as the second argument.

# The keys() and values() methods return a view object with all the keys and values
# in the dictionary respectively

pizza.keys() # dict_keys(['name', 'price', 'calories_per_slice', 'toppings'])
pizza.values() # dict_values(['Margherita', 8.9, 250, ['mozzarella', 'basil']])

