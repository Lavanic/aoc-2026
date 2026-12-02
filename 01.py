from aocd import get_data
from collections import Counter
from math import prod

data = get_data(day=1, year=2026)

count = Counter(map(int, data.splitlines()))
res = prod(num for num, _ in count.most_common(3))

print(res)
