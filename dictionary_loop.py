# Showcasing techniques to loop over dictionaries:

# Dictionary to be used:
products = {
    'Laptop': 990,
    'Smartphone': 600,
    'Tablet': 250,
    'Headphones': 70,
}

# If we want to offer a 20% discount on all our products, 
# we can loop over all the key-value pairs and modify the 
# prices.

# looping over values
print('\nLooping over values:')
for price in products.values():
    print(price) # will print the values stored in products

# Looping over keys
# you can use .keys() deliberately or just use products directly
print('\nLooping over keys:')
for product in products.keys():
    print(product)

# Looping over key value pairs
# you can use .items() for this.
print('\nLooping over key-value pairs:')
for product in products.items():
    print(product)

# You can also store the key and value in separate loop variables
# like this
print('\nUsing 2 loop variables:')
for product, price in products.items():
    print(product, price)

# Now to apply the 20% discount we would multiply price by 0.8
# and reassign it as the value of the product key

print('\nApplying discount:')
for product, price in products.items():
    products[product] = round(price * 0.8)
    print(product, products[product])

# Using enumerate() to track a counter
# iterating over the key-value pairs while keeping track of
# a counter. Essentially acts as an index or count for that
# element within the loop.

# returns an enumerate object, which assigns an integer to
# each key-value pair, like a counter.

# can start the counter from any number, but by default, it
# starts from 0.

# let's iterate over the products dictionary.
print('\nIterating using enumerate():')
for product in enumerate(products):
    print(product)

# Can assign the values to separate loop variables.
# index and product for our example below. This is
# what you will commonly see when you work with enumerate()
print('\nIterating with enumerate() using 2 variables:')
for index, product in enumerate(products):
    print(index, product)

# Using enumerate() with Values and Items:
# If you need to iterate over the values, you can replace 
# products by products.values()
print('\nIterating with enumerate() passing values:')
for price in enumerate(products.values()):
    print(price)

# can also use 2 separate values
print('\nIterating with enumerate() passing values using 2 variables:')
for index, price in enumerate(products.values()):
    print(index, price)

# can use items() you can get the entire key-value pair in 
# addition to the 'index' or 'counter'
print('\nIterating with items() with a counter:')
for index, product in enumerate(products.items()):
    print(index, product)

# Customizing the starting count
# pass a second argument to the enumerate() see example below
print('\nCustomizing starting count:')
for index, product in enumerate(products.items(), 1):
    print(index, product)
