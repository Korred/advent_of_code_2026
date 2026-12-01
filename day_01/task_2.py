from collections import Counter
from math import prod

with open("input.txt", "r") as f:
    ids = [int(line.strip()) for line in f]

counter = Counter(ids)
result = prod([num for num, _ in counter.most_common()[-3:]])
print(f"Result: {result}")
