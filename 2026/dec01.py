# Dec 1 part 1
nums = [int(x) for x in open("inputs/dec1.txt").read().splitlines()]
freq = {x: nums.count(x) for x in set(nums)}
top_3 = [x[0] for x in sorted(freq.items(), key=lambda y: y[1], reverse=True)[:3]]
print(top_3[0] * top_3[1] * top_3[2])

# Dec 1 part 2
bottom_3 = [x[0] for x in sorted(freq.items(), key=lambda y: y[1])[:3]]
print(bottom_3[0] * bottom_3[1] * bottom_3[2])