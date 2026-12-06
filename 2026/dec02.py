# Dec 2 part 1
program = open("inputs/dec2.txt").read().strip()
pattern = "roygbv"
current, count = "r", 0
for next in program:
    count += ((pattern.index(next) - pattern.index(current)) % len(pattern)) or len(pattern)
    current = next
print(count)

# Dec 2 part 2
program = sorted(program, key=lambda i: {"r": 0, "v": 1, "b": 2, "g": 3, "y": 4, "o": 5}[i])
current, count = "r", 0
for next in program:
    count += ((pattern.index(next) - pattern.index(current)) % len(pattern)) or len(pattern)
    current = next
print(count)