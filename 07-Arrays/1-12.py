categories = ["Food", "Transport", "Rent","Entertainment"]
expenses = [500, 150, 1000, 200]

most_expensive = max(expenses)
print(f"The most expensive category is {categories[expenses.index(most_expensive)]} with an expense of {most_expensive}.")