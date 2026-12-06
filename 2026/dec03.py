# Dec 3 part 1
map = [(x, y) for y, l in enumerate(open("inputs/dec3.txt").read().splitlines())
       for x, char in enumerate(l) if char == "#"]
count = sum(x1 != x2 and y1 != y2 and abs(x1 - x2) == abs(y1 - y2)
            and (x1, y2) in map and (x2, y1) in map
            for (x1, y1) in map for (x2, y2) in map) // 4
print(count)

# Dec 3 part 2
map = sorted([(x, y) for (x, y) in map], key=lambda i: (i[0], i[1]))
count = 0
for (x1, y1) in map:
    for (x2, y2) in map:
        dx, dy = x2 - x1, y2 - y1
        if dx <= 0 or dy < 0:
            continue
        count += (x1 - dy, y1 + dx) in map and (x2 - dy, y2 + dx) in map
print(count)