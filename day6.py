from collections import defaultdict

data = open("inputs/day6.txt").read().splitlines()

nbrs = defaultdict(set)
for line in data:
    a, rest = line.split("-")
    for b in rest.split(","):
        nbrs[a].add(b)
        nbrs[b].add(a)

## 1

left = dict(nbrs)  # peel a copy, part 2 needs the full graph
while len(left) > 1:
    ring = {n for n, ns in left.items() if len(ns) < 4}
    left = {n: ns - ring for n, ns in left.items() if n not in ring}

print(next(iter(left)))


## 2

def distances(start):
    # number of wire-steps from start to every light
    dist = {start: 0}
    todo = [start]
    for light in todo:
        for n in nbrs[light]:
            if n not in dist:
                dist[n] = dist[light] + 1
                todo.append(n)
    return dist

side = int(len(nbrs) ** 0.5)
corners = [n for n, ns in nbrs.items() if len(ns) == 2]

# corner a is (0, 0); corner b is a neighbouring corner, at (0, side - 1)
a = corners[0]
da = distances(a)
b = next(c for c in corners if da[c] == side - 1)
db = distances(b)

# da = row + col   and   db = row + (side - 1 - col)
pos = {}
for light in nbrs:
    row = (da[light] + db[light] - (side - 1)) // 2
    col = (da[light] - db[light] + (side - 1)) // 2
    pos[light] = (row, col)
print(pos)
targets = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}

def orient(p, flip, turns):
    # one of the 8 ways to flip and rotate the square
    x, y = p
    if flip:
        x, y = y, x
    for _ in range(turns):
        x, y = y, side - 1 - x
    return x, y

for flip in (False, True):
    for turns in range(4):
        # light 1 fixes the shift for this orientation
        x1, y1 = orient(pos["1"], flip, turns)
        dx, dy = targets["1"][0] - x1, targets["1"][1] - y1

        def place(light):
            x, y = orient(pos[light], flip, turns)
            return x + dx, y + dy

        # lights 2 and 3 tell if the orientation is the right one
        if all(place(light) == t for light, t in targets.items()):
            print(place("2026"))
