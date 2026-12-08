import re

with open("files.txt", 'r', encoding='utf-8') as file:
    for line in file:
        filename = line.strip()
        if re.search(r'\.[a-zA-Z0-9]{4}$', filename):
            print(filename)