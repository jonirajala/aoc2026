data = open("inputs/day1.txt").read().splitlines()


###### 1

from collections import Counter

ids = [int(x[0]) for x in Counter(data).most_common()[:3]]
print(ids)
mul = 1
for i in ids: mul *= i

print(mul)


###### 2

ids = [int(x[0]) for x in Counter(data).most_common()[-3:]]
print(ids)
mul = 1
for i in ids: mul *= i

print(mul)