from collections import defaultdict

# read input
debug = False
lines = None
if debug:
    lines = open('2026/04/input_sample.txt', 'r').readlines()
else:
    lines = open('2026/04/input.txt', 'r').readlines()

# function to get k-period of repeating substring
def kperiod(s):
    for k in range(1, len(s) + 1):
        # initialise dict set
        buckets = defaultdict(set)

        # loop over all chars in string
        # and dump into buckets according to i % k
        for i in range(len(s)):
            bucket = i % k
            if s[i] != "?":
                buckets[bucket].add(s[i])

                # if any bucket exceeds length 1, break to save compute
                if len(buckets[bucket]) > 1:
                    break

        # check if this k-period is valid, no bucket should have len > 1
        valid = True
        for _, v in buckets.items():
            if len(v) > 1:
                valid = False
                break

        if valid:
            return k
        # if not, increase k and try next iteration
    print(f"Something broke on string {s}")
    return -1

# run through the big string and get min. instructions to gen. barcode
big_line = ""
for line in lines:
    s = line.strip()
    big_line += s

total_instr = kperiod(big_line)

print(f"Total instructions required: {total_instr}")