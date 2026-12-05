from collections import deque

# function used only for testing
def btn_press(btns, max_digits=3):
    currval = "0"
    for btn in btns:
        if btn != None:
            tmp = parse(currval, btn)
            if len(tmp) <= max_digits:
                currval = tmp
    return currval

def reachable(btns, max_digits, max_presses=None):
    """Every value reachable from 0 in at most max_presses presses
    (no limit if None), as a set of ints. BFS over display values: a
    button's effect depends only on the current value, so each value
    only needs to be expanded once."""
    seen = {"0"}
    queue = deque([("0", 0)])
    while queue:
        cur, presses = queue.popleft()
        if presses == max_presses:
            continue
        for btn in btns:
            nxt = parse(cur, btn)
            if len(nxt) > max_digits:  # button does nothing
                continue
            if nxt not in seen:
                seen.add(nxt)
                queue.append((nxt, presses + 1))
    return {int(s) for s in seen}

def append_display(currval, val):
    if currval == "0":
        return val
    
    return currval + val

def get_octal(currval):
    tmp = int(currval)
    return oct(tmp)[2:]

def bksp(currval):
    if len(currval) <= 1:
        return "0"
    else:
        return currval[:len(currval)-1]

def multiply(currval, val):
    tmp = int(currval) * int(val)
    return str(tmp)

def divide(currval, val):
    tmp = int(currval) // int(val)
    return str(tmp)

def substitute(currval, oldval, newval):
    return currval.replace(oldval, newval)

def parse(currval, instr):
    instr = instr.replace("[", "").replace("]", "")
    if instr.isdigit():
        return append_display(currval, instr)
    if "*" in instr:
        instr = instr.replace("*", "")
        return multiply(currval, instr)
    if "/" in instr:
        instr = instr.replace("/", "")
        return divide(currval, instr)
    if "->" in instr:
        instr = instr.split("->")
        return substitute(currval, instr[0], instr[1])
    elif "oct" in instr:
        return get_octal(currval)
    elif "bksp" in instr:
        return bksp(currval)

# test the basic parser on the examples provided in the problem text
if __name__ == "__main__":
    assert btn_press(["[9]", "[oct]", "[bksp]"]) == "1"
    assert btn_press(["[9]", "[/2]", "[/2]"]) == "2"
    assert btn_press(["[9]", "[/2]"]) == "4"
    assert btn_press(["[9]", "[oct]", "[/2]"]) == "5"
    assert btn_press(["[9]", "[*9]", "[bksp]"]) == "8"
    assert btn_press(["[9]"]) == "9"
    assert btn_press(["[9]", "[oct]"]) == "11"
    assert btn_press(["[9]", "[oct]", "[oct]"]) == "13"
    assert btn_press(["[9]", "[/2]", "[*9]"]) == "36"
    assert btn_press(["[9]", "[*9]", "[/2]"]) == "40"
    assert btn_press(["[9]", "[9]", "[/2]"]) == "49"
    assert btn_press(["[9]", "[*9]"]) == "81"
    assert btn_press(["[9]", "[*9]", "[1->9]"]) == "89"
    assert btn_press(["[9]", "[9]"]) == "99"
    assert btn_press(["[9]", "[oct]", "[9]"]) == "119"
    assert btn_press(["[9]", "[*9]", "[oct]"]) == "121"
    assert btn_press(["[9]", "[9]", "[oct]"]) == "143"
    assert btn_press(["[9]", "[*9]", "[*9]"]) == "729"
    assert btn_press(["[9]", "[*9]", "[9]"]) == "819"
    assert btn_press(["[9]", "[9]", "[*9]"]) == "891"
    assert btn_press(["[9]", "[9]", "[9]"]) == "999"