from collections import defaultdict, Counter

# read input
debug = False
lines = None
if debug:
    lines = open('2026/01/input_sample.txt', 'r').readlines()
else:
    lines = open('2026/01/input.txt', 'r').readlines()

vals = defaultdict(int)
for val in lines:
    vals[val.strip()] += 1

mc = [int(k) for k,_ in Counter(vals).most_common(3)]
result = mc[0] * mc[1] * mc[2]
print(result)