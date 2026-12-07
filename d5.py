
def press(i, b):
    if len(b) == 1:
        return int(str(i) + b)
    elif b[0] == '*':
        return (i * int(b[1:]))
    elif b[0] == '/':
        return (i // int(b[1:]))
    elif b[0] == 'o':
        return (int(format(i, 'o')))
    elif b[0] == 'b':
        return (i//10)
    else:
        return int(str(i).replace(b[0], b[3]))


def p1(buttons):
    seen = {0}
    vals = {0}

    for _ in range(3):
        next_vals = set()
        for v in vals:
            for b in buttons:
                next_v = press(v, b)
                next_vals.add(next_v)
        
        seen |= next_vals
        vals = next_vals

    return sum(seen)

def p2(buttons):
    seen = {0}
    vals = {0}

    while vals:
        next_vals = set()
        for v in vals:
            for b in buttons:
                next_v = press(v, b)
                if next_v > 9999:
                    next_v = v
                next_vals.add(next_v)
        
        
        vals = next_vals - seen
        seen |= next_vals

    return sum(seen)
            





def main():
    with open("d5.txt") as f:
        buttons = [t.strip('[]') for t in f.read().split()]
    print(p1(buttons))
    print(p2(buttons))

if __name__ == "__main__":
    main()