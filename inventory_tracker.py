# Practicing writing Python functions and applying loical and global scope to
# build a kitchen inventory tracker.

available_eggs = 1
available_flour = 2
available_sugar = 3

# checks what's in the kitchen and generates a report
def check_kitchen_stock():
    total_items = available_eggs + available_flour + available_sugar
    print(f'The kitchen has {total_items} total items:')
    print(f'- {available_eggs} eggs')
    print(f'- {available_flour} flour')
    print(f'- {available_sugar} sugar')

# to use eggs
def use_eggs(available_eggs, eggs_to_use):
    # check if we have enough eggs
    if eggs_to_use > available_eggs: #exits if we dont have enough eggs.
        print("The kitchen does not have enough eggs.")
        return available_eggs 

    # if we have enough eggs:
    print(f'{eggs_to_use} egg(s) used out of {available_eggs} available.')
    return available_eggs - eggs_to_use

# checks whether an egg is available and uses them
def make_fried_egg(available_eggs):
    has_enough_eggs = available_eggs >= 1
    if has_enough_eggs:
        available_eggs = use_eggs(available_eggs, 1)
        print("Made a fried egg. Yummy!")
    else:
        print("Could not make a fried egg. Not enough eggs!")
    return available_eggs

# check inventory
check_kitchen_stock()

# updating inventory
available_eggs = make_fried_egg(available_eggs)

# check stock again
check_kitchen_stock()
use_eggs(available_eggs, 1)

