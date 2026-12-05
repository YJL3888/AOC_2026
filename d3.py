import enum
with open('d3.txt', 'r') as f:
    data = f.read()

def p1(data):
    ans = 0
    lines = data.split('\n')
    for y in range(len(lines)):
        for x in range(len(lines[0])):
            if lines[x][y] != ".":
                for yy in range(len(lines)):
                    for xx in range(len(lines[0])):
                        if x < xx and y < yy and (xx-x == yy-y):
                            if lines[x][y] == "#" and lines[x][yy] == "#" and lines[xx][y] == "#" and lines[xx][yy] == "#":
                                ans += 1

    return ans

def p2(data):
    ans = 0
    combinations = set()
    for y, line in enumerate(data.split('\n')):
        for x, ch in enumerate(line):
            if ch != '.':
                combinations.add((x, y))

    for (x,y) in combinations:
        for (xx, yy) in combinations:
            if (x,y) != (xx,yy):
                dx = xx-x
                dy = yy-y

                third_point = (x-dy, y+dx)
                fourth_point = (xx-dy, yy+dx)

                if third_point in combinations and fourth_point in combinations:
                    ans += 1
    
    return ans//4

def main():
    print(p1(data))
    print(p2(data))

if __name__ == '__main__':
    main()
    