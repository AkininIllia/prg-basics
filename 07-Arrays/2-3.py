# Weekly expenses for different categories
# [Food, Transport, Utilities]
monthly_expenses = [
   [200, 50, 100],  # Week 1
   [180, 60, 110],  # Week 2
   [220, 55, 105],  # Week 3
   [210, 65, 95]    # Week 4
]

# Calculates expenses
# Use loop statements
total_expenses = [0, 0, 0]
total_weekly_expenses = [0, 0, 0, 0]
total_monthly_expenses = 0

for week in range(len(monthly_expenses)):
   for category in range(len(monthly_expenses[week])):
      total_expenses[category] += monthly_expenses[week][category]
      total_weekly_expenses[week] += monthly_expenses[week][category]
      total_monthly_expenses += monthly_expenses[week][category]

# Print expenses
print('MONTHLY EXPENSES')
print('----------------')
print('Food:', total_expenses[0])
print('Transport:', total_expenses[1])
print('Utilities:', total_expenses[2])
print('Week 1:', total_weekly_expenses[0])
print('Week 2:', total_weekly_expenses[1])
print('Week 3:', total_weekly_expenses[2])
print('Week 4:', total_weekly_expenses[3])
print('---------------')
print('TOTAL:', total_monthly_expenses)