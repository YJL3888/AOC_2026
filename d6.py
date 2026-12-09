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
        
def build(data):
    neighbours = defaultdict(set)
    for line in data:
        left, right = line.split("-")
        for other in right.split(","):
            neighbours[left].add(other)
            neighbours[other].add(left)
    return neighbours


def untangle(neighbours):
    placed = set()

    corner = next(l for l in neighbours if len(neighbours[l]) == 2)
    row = [corner]
    placed.add(corner)
    while len(row) == 1 or len(neighbours[row[-1]]) != 2:
        for other in neighbours[row[-1]]:
            if other not in placed and len(neighbours[other]) < 4:
                row.append(other)
                placed.add(other)
                break

    grid = [row]
    while len(placed) < len(neighbours):
        new_row = []
        for light in grid[-1]:
            for other in neighbours[light]:
                if other not in placed:
                    new_row.append(other)
        placed.update(new_row)
        grid.append(new_row)
    return grid


def rotate(grid):
    return [list(row) for row in zip(*grid[::-1])]


def flip(grid):
    return grid[::-1]


def p2(data, targets={"1": (47, 30), "2": (29, 59), "3": (56, 35)}, want="2026"):
    grid = untangle(build(data))

    for attempt in range(8):
        where = {}
        for x, row in enumerate(grid):
            for y, light in enumerate(row):
                where[light] = (x, y)
        dx = targets["1"][0] - where["1"][0]
        dy = targets["1"][1] - where["1"][1]

        if all((where[l][0] + dx, where[l][1] + dy) == targets[l] for l in targets):
            return (where[want][0] + dx, where[want][1] + dy)

        grid = rotate(grid)
        if attempt == 3:
            grid = flip(grid)

def main():
    with open("d6.txt", "r") as f:
        data = f.read().strip().splitlines()
    print(f"Part 1: {p1(data)}")
    print(f"Part 2: {p2(data)}")

if __name__ == "__main__":
    main()