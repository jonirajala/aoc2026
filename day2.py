data = open("inputs/day2.txt").read().splitlines()
data = data[0]


waypoints = 'roygbv'

### 1

pos = 0 # r
steps = 0
for ins in data:
    if ins in list(waypoints[pos+1:]): steps += list(waypoints[pos+1:]).index(ins) + 1
    else: steps += list(waypoints).index(ins) + len(waypoints) - pos
    pos = list(waypoints).index(ins) 

print(steps)

### 2

pos = 0 # r
steps = 0

ds = 'roygbvroygbv'
a = ds[list(ds).index(waypoints[pos]) + 1 : list(ds).index(waypoints[pos]) + 7][::-1]
data = list(data)
for i in range(len((data)[1:])):
    rest = data[i:]
    for ins in a:
        if ins in rest:
            data[i], data[i + rest.index(ins)] = data[i + rest.index(ins)], data[i]
            break



# print(data)
pos = 0 # r
steps = 0
for ins in data:
    if ins in list(waypoints[pos+1:]): steps += list(waypoints[pos+1:]).index(ins) + 1
    else: steps += list(waypoints).index(ins) + len(waypoints) - pos
    pos = list(waypoints).index(ins) 

print(steps)

# 6271