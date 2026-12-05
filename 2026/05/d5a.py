import microwave

# read input
debug = False
lines = None
if debug:
    lines = open('2026/05/input_sample.txt', 'r').readlines()
else:
    lines = open('2026/05/input.txt', 'r').readlines()

btns = lines[0].strip().split()

print(sum(microwave.reachable(btns, max_digits=3, max_presses=3)))
