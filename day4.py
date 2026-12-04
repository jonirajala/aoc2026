
data = open("inputs/day4.txt").read().splitlines()


# ugly brute force
# import itertools
# colors = list('roygbv')
# print(colors)

# chars = {
#     n: [
#         p for p in itertools.product(colors, repeat=n)
#         if n == 1 or len(set(p)) > 1
#     ]
#     for n in range(1, 9)
# }

# def mask_chars(n, positions, pattern_len):
#     return [
#         ''.join(
#             '?' if i in positions else s[i % len(s)]
#             for i in range(n)
#         )
#         for s in chars[pattern_len]
#     ]

# tot = 0

# for barcode in data:
#     positions = [i for i, c in enumerate(barcode) if c == '?']

#     for k in range(1, 9):
#         if barcode in mask_chars(len(barcode), positions, k):
#             tot += k
#             break


# print(tot)



data = "".join(data)
def period(barcode):
    for k in range(1, len(barcode) + 1):
        if all(len(set(barcode[i::k]) - {"?"}) <= 1 for i in range(k)):
            return k

print(period(data))