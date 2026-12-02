from collections import defaultdict

# read input
debug = False
lines = None
if debug:
    lines = open('2026/02/input_sample.txt', 'r').readlines()
else:
    lines = open('2026/02/input.txt', 'r').readlines()

# define points
P = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}

# distance funtion
def dist(w1, w2):
    i1 = P[w1]
    i2 = P[w2]

    if i2 <= i1:
        i2 += len(P)
    
    return i2 - i1

# load waypoints
wps = lines[0].strip()
W = defaultdict(int)
for wp in wps:
    W[wp] += 1

wps = ('r' * W['r']) + ('v' * W['v']) + ('b' * W['b']) + ('g' * W['g']) + ('y' * W['y']) + ('o' * W['o'])

# run through waypoints
total_dist = 0
curr_wp = 'r'
for next_wp in wps:
    # get dist and add to total
    total_dist += dist(curr_wp, next_wp)

    # replace current node with wp
    curr_wp = next_wp

print(total_dist)