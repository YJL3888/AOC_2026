from collections import defaultdict

def p1(data):
    neighbours = defaultdict(set)

    for line in data:
        left, right = line.split("-")
        for other in right.split(","):
            neighbours[left].add(other)
            neighbours[other].add(left)

    remain = set(neighbours)

    while len(remain) > 1:
        outer = set()
        for light in remain:
            count = sum(1 for other in neighbours[light] if other in remain)
            if count < 4:
                outer.add(light)

        remain -= outer

    return remain.pop()
        

def p2(data):
    pass

def main():
    with open("d6.txt", "r") as f:
        data = f.read().strip().splitlines()
    print(f"Part 1: {p1(data)}")
    # print(f"Part 2: {p2(data)}")

if __name__ == "__main__":
    main()