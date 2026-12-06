from collections import defaultdict



def p1(line):
    length = len(line)
    for size in range(1, length+1):
        positions = defaultdict(str)
        works = True
        for i, c in enumerate(line):
            
            if c != '?':
                if positions[i%size] and c != positions[i%size]:
                    works = False
                    break
                positions[i%size] = c
        if works:
            return size
    return 1

def p2():
    pass

def main():
    with open('d4.txt', 'r') as f:
        lines = f.read()

    ans1 = 0
    for line in lines.split():
        ans1 += p1(line)
    
    print(ans1)

    print(p1(''.join(lines.split())))



if __name__ == "__main__":
    main()