with open('powers.txt', 'w', encoding='utf-8') as file:
    for number in range(1, 101):
        second_power = number ** 2
        third_power = number ** 3
        line = f"{number},{second_power},{third_power}"
        
        print(line)
        file.write(line + '\n')