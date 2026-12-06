# Dec 4 part 1
barcodes = open("inputs/dec4.txt").read().splitlines()
count = 0
for barcode in barcodes:
    for i in range(1, len(barcode) + 1):
        groups = [None] * i
        for j, c in enumerate(barcode):
            if c != "?":
                k = j % i
                if groups[k] not in (None, c):
                    break
                groups[k] = c
        else:
            count += i
            break
print(count)

# Dec 4 part 2
barcode = "".join(barcodes)
count = 0
for i in range(1, len(barcode) + 1):
    groups = [None] * i
    for j, c in enumerate(barcode):
        if c != "?":
            k = j % i
            if groups[k] not in (None, c):
                break
            groups[k] = c
    else:
        count += i
        break
print(count)
