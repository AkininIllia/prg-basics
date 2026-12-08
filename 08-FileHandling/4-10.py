###
# Prints clothing products with price < 60 and stock < 40
#
import csv

with open('clothing.csv', mode='r', newline='', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    for row in reader:
        price = float(row['Price'])
        stock = int(row['Stock_Quantity'])
        
        if price < 60 and stock < 40:
            print(f"{row['Product_Name']} - Price: {price}, Stock: {stock}")