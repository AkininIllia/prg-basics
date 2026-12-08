file_name = "it_company.csv"

with(open(file_name, 'r', encoding='utf-8') as file):
    lines = file.readlines()

for i in range(0, len(lines), 5):
    for line in lines[i:i+5]:
        print(line.strip())

    if i + 5 < len(lines):
        input("Press Enter to continue...")