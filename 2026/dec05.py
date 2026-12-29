# Dec 5 part 1
buttons = [b[1:-1] for b in open("inputs/dec5.txt").read().split()]
numbers, frontier = {0}, {0}

def press(n, button):
    if button == "oct":
        return int(oct(n)[2:]) if n else 0
    if button == "bksp":
        return n // 10
    if button.startswith("*"):
        return n * int(button[1:])
    if button.startswith("/"):
        return n // int(button[1:])
    if "->" in button:
        a, b = button.split("->")
        return int(str(n).replace(a, b))
    return int(str(n or "") + button)

for _ in range(3):
    frontier = {press(n, b) for n in frontier for b in buttons} - numbers
    numbers |= frontier

print(sum(numbers))

# Dec 5 part 2
def capped_press(n, button):
    new = press(n, button)
    return new if new <= 9999 else n

numbers, frontier = {0}, {0}

for _ in range(10000 * len(buttons)):
    frontier = {capped_press(n, b) for n in frontier for b in buttons} - numbers
    if not frontier:
        break
    numbers |= frontier

print(sum(numbers))
