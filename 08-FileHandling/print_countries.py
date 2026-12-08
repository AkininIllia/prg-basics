###
# Reads from file, line by line
#
number = 1
with open('countries.txt', 'r') as file:
    for line in file:
        print(f"{number}. {line}", end="")
        number += 1