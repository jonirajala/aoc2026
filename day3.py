data = open("inputs/day3.txt").read().splitlines()


## 1

def check_pos(row, col):
    if (row >= len(data) or col >= len(data[0])) or data[row][col] != '#': return False
    return True

squares = 0
for i, row in enumerate(data):
    for j, col in enumerate(row):
        if col == '#':
            for k in range(1, len(row) - j):
                if row[j+k] == '#':
                    if check_pos(i+k, j) and check_pos(i+k, j+k):
                        squares += 1


print(squares)


## 2


## check normal squares
squares = 0
for i, row in enumerate(data):
    for j, col in enumerate(row):
        if col == '#':
            for k in range(1, len(row) - j):
                if row[j+k] == '#':
                    if check_pos(i+k, j) and check_pos(i+k, j+k):
                        squares += 1

## check rotated squares
for i, row in enumerate(data):
    for j, col in enumerate(row):
        if col == '#':
            for i2 in range(i+1, len(data)):
                for j2 in range(0, j):
                    if data[i2][j2] == '#':
                        if check_pos(i+abs(j-j2), j+abs(i-i2)) and check_pos(i+abs(i-i2)+abs(j-j2), j2+abs(i-i2)):
                            squares += 1



print(squares)
