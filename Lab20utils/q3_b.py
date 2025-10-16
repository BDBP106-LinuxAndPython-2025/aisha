f = open("stringmatrix.dat", "r")   # Open the file for reading
lines = f.readlines()
f.close()                           # Close the file after reading

# matrix into a 2D list
grid = [line.strip().split() for line in lines]
print("2D grid:", grid)

# Columns as separate lists
num_cols = len(grid[0])
columns = [[row[j] for row in grid] for j in range(num_cols)]
print("Columns:", columns)

# Major diagonal
diagonal = [grid[i][i] for i in range(min(len(grid), num_cols))]
print("Diagonal:", diagonal)