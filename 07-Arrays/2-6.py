arr = [
   [0,0,0],
   [0,0,0],
   [0,0,0]
]

#Create a program that replaces the values of the main diagonal with 1. Use a loop statement. Print the modified array. Sample result:

for i in range(len(arr)):
   arr[i][i] = 1

print(arr)