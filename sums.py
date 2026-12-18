# sum() - used to get the sum from an iterable like a list or tuple.

numbers = [5, 10, 15, 20]
total = sum(numbers)
print(total) # Result: 50

# you can also pass in an optional start argument which sets the initial value
# for the summation.

numbers = [5, 10, 15, 20]
total = sum(numbers, 10) # positional argument
print(total) # 60

# can also use the start argument as a keyword like this:

numbers = [5, 10, 15, 20]
total = sum(numbers, start=10) # keyword argument
print(total) # 60