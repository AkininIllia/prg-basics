names = ["Genowefa", "Onufry", "Celestyna", "Alojzy", "Pankracy"]
longest = names

for name in names:
    if len(name) > len(longest):
        longest = name

print("Names:", *names)
print("Longest name:", longest)