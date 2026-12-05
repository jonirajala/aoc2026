data = open("inputs/day5.txt").read().splitlines()


ins = [i.replace('[', '').replace(']', '') for i in list(data[0].split(" "))]

from itertools import product

# 1


combs = [
    c
    for n in range(1, 4)
    for c in product(ins, repeat=n)
]

reached = []
for comb in combs:
    
    x = 0
    for ins in comb:
        
        if len(ins) == 1: # number
            if x == 0:
                x = int(ins)
            else:
                x = str(x) + str(ins)

        elif ins[0] == '*':
            x = int(x) * int(ins[1])
    
        elif ins[0] == '/':
            x = int(int(x) / int(ins[1]))
        
        elif '->' in ins:
            x = str(x).replace(ins[0], ins[-1])

        elif ins == 'oct':
            x = oct(int(x))[2:]

        elif ins == 'bksp':
            if x == 0:
                continue
            elif len(str(x)) == 1:
                x = 0
            else:
                x = str(x)[:-1]




    reached.append(int(x))


uniques = sorted(set(reached))
# print(uniques)
print(sum(uniques))


# 2
ins = [i.replace('[', '').replace(']', '') for i in list(data[0].split(" "))]

reached = set()
todo = [0]
while todo:
    starting_x = todo.pop()
    for inst in ins:
        if len(inst) == 1: # number
            if int(starting_x) == 0:
                x = int(inst)
            elif len(str(starting_x)) < 4:
                x = str(starting_x) + str(inst)
            else:
                x = starting_x

        elif inst[0] == '*':
            if len(str(int(starting_x) * int(inst[1]))) <= 4:
                x = int(starting_x) * int(inst[1])
            else:
                x = starting_x
    
        elif inst[0] == '/':
            x = int(int(starting_x) / int(inst[1]))
        
        elif '->' in inst:
            x = str(starting_x).replace(inst[0], inst[-1])

        elif inst == 'oct':
            if len(str(oct(int(starting_x))[2:])) <= 4:
                x = oct(int(starting_x))[2:]
            else:
                x = starting_x

        elif inst == 'bksp':
            if int(starting_x) == 0:
                continue
            elif len(str(starting_x)) == 1:
                x = 0
            else:
                x = str(starting_x)[:-1]

        else:
            x = starting_x

        if int(x) not in reached:
            reached.add(int(x))
            todo.append(int(x))



print(sum(reached))
