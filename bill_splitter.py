# This tool will calculate how much each person owes after adding meal costs
# and a tip.

# starting
running_total = 0
num_of_friends = 4

# bill info
appetizers = 37.89
main_courses = 57.34
desserts = 39.39
drinks = 64.11

# running total
running_total += appetizers + main_courses + desserts + drinks
print(f'Total bill so far: {running_total:.2f}')

# tip
tip = running_total * 0.25 # the group is leaving a 25% tip
print(f'Tip amount: {tip:.2f}')

# update the running total
running_total += tip
print(f'Total with tip: {running_total:.2f}')

# split the bill among the group
final_bill = running_total / num_of_friends
print(f'Bill per person: {final_bill:.2f}')

# determine how much each person pays
each_pays = round(final_bill, 2)
print(f'Each person pays: {each_pays:.2f}')