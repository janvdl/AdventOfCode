# read input
debug = False
lines = None
if debug:
    lines = open('2026/03/input_sample.txt', 'r').readlines()
else:
    lines = open('2026/03/input.txt', 'r').readlines()

# find all # points
points = []
for i in range(len(lines)):
    for j in range(len(lines[i])):
        if lines[i][j] == '#':
            points.append(tuple([i, j]))

# loop over points, find top-left
squares = 0
existing_squares = []

for tl in points:
    for tr in points:
        # top-right point must be right of top-left
        if tl == tr or tl[1] > tr[1]:
            continue

        # find distance between top-left and top-right points
        dist = (tr[0] - tl[0], tr[1] - tl[1])

        # find theoretical bottom-left and bottom-right points
        bl = (tl[0] + dist[1], tl[1] - dist[0])
        br = (tr[0] + dist[1], tr[1] - dist[0])

        is_square = bl in points and br in points

        if is_square:
            sq_points = set([tl, tr, bl, br])
            if sq_points not in existing_squares:
                squares += 1
                existing_squares.append(sq_points)
                print(f"TL: {tl}, TR: {tr}, BL: {bl}, BR: {br}")

print(f"Total squares: {squares}")