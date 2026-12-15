import sys

# Read all numbers at once
data = sys.stdin.read().split()
m = int(data[0])    # Number of rows
n = int(data[1])    # Number of columns

numbers = list(map(int, data[2:])) # The m * n altitudes, row after row

# Cut the flat list into m rows of n values: grid[row][column] is an altityude
grid = [numbers[i * n:(i + 1) * n] for i in range(m)]

# Linear arrangement: one(altitude, row, column) entry for every cell
cells = []

for r in range(m):                          # row positions 0 till m-1
    for c in range(n):                      # column positions 0 till n-1
        cells.append((grid[r][c], r, c))    # (altitude, row, column)

# Sort from the lowest altitude to the highest
cells.sort()

# The 8 neighbor directions as (row change, column change) pairs
row_moves = [-1, -1, -1, 0, 0, 1, 1, 1]
col_moves = [-1, 0, 1, -1, 1, -1, 0, 1]

# dp[r][c] = cells on the longest run starting at (r,c)
dp = [[1] * n for _ in range(m)]

for value, r, c in cells:           # lowest altitude first
    best_length = 0                 # Best dp value among lower neighbors
    for k in range(len(row_moves)):
        nr = r + row_moves[k]       # Neighbor's row
        nc = c + col_moves[k]       # Neighbor's column

        # Skip neighbors that fall of the grid
        if not (0 <= nr < m and 0 <= nc < n):
            continue

        if grid[nr][nc] < grid [r][c]:
            best_length = max(best_length, dp[nr][nc])

    # This cell plus the best run that continues from a lower neighbor
    dp[r][c] = 1 + best_length

# The run can start anywhere, so take the largest value in the whole table
# dp counts cells, but the assignement asks for the path length in moves
longest_path = (max(max(row) for row in dp) - 1)
print(longest_path)










