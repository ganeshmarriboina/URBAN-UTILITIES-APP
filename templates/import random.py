import random

# 5x5 grid
#  1 = dirt (+1)
# -1 = obstacle (-1)
#  0 = empty
grid = [
    [0, 0, 0, -1, 0],
    [0, 1, 0,  0, 0],
    [0, 0, -1, 1, 0],
    [0, 0, 0,  0, 0],
    [-1,0, 0,  1, 0]
]

row, col = 0, 0   # start position
reward = 0

print("Start at (0,0)")

for step in range(10):
    move = random.choice(["up", "down", "left", "right"])

    if move == "up" and row > 0:
        row -= 1
    elif move == "down" and row < 4:
        row += 1
    elif move == "left" and col > 0:
        col -= 1
    elif move == "right" and col < 4:
        col += 1

    reward += grid[row][col]
    print("Step", step+1, "-> Position:", (row, col), "Reward:", grid[row][col])

print("Total Reward:", reward)