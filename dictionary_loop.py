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
