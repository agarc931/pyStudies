# Using range
print('Printing range directly:')
print(range(4)) # range(0, 4)

print('---------------------------------------------------------------')

print('Printing range of numbers using for loop:')
# printing a range of numbers
for num in range(4):
    print(num)

print('---------------------------------------------------------------')

print('Printing range of numbers using for loop with start and stop:')
# using start and stop
for num in range(1,4):
    print(num)

print('---------------------------------------------------------------')

print('Printing range of numbers using step 2:')
# Using step
for num in range(2,11,2):
    print(num)

print('---------------------------------------------------------------')

print('Printing range using negative step value:')
# negative step value
for num in range(40, 0 , -10):
    print(num)

print('---------------------------------------------------------------')
# negative start value
print('Printing range using negative start value:')
for num in range(-40, 0 , -10):      # exits out since the start is already smaller than the -10 increment toward 0.
    print(num)
for num in range(-40, 0, 10):        # counting positive the output is heading towards the 0
    print(num)

print('---------------------------------------------------------------')
# Using range to create a list using a constructor.
print('Creating a list using range:')
numbers = list(range(2,11,2))       # [2, 4, 6, 8, 10]
print(numbers)