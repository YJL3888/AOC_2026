from collections import defaultdict


coordinates = defaultdict(list)
with open("d7.txt", "r") as f:
    lines = f.read().splitlines()
    for line in lines:
            words = line.split()
            cur = []
            if "at" in words:
                cur.append("at")
                cur.append(words[-1])
            elif "between" in words:
                cur.append("between")
                cur.append(words[3])
                cur.append(words[5])
            elif "from" in words:
                cur.append("from")
                cur.append(words[-1])
                cur.append(words[2])
            else:
                print("UNEXPECTED FORMAT:", words)
            coordinates[words[0]] = cur


"""
3 formats
A is at
A is at 10606,13707

A is between 
D is between E and B

G is +0,-0 from H
from A
"""

def d1():
    return get("SHOVEL")

def get(name):
    if coordinates[name][0] == "at":
        return coordinates[name][1]
    
    elif coordinates[name][0] == "between":
        l1 = get(coordinates[name][1])
        l2 = get(coordinates[name][2])
        l1 = l1.split(",")
        l2 = l2.split(",")
        x = (int(l1[0]) + int(l2[0]))//2
        y = (int(l1[1]) + int(l2[1]))//2
        ans = str(x)+","+str(y)
        coordinates[name] = ["at",ans]
        return ans
    
    elif coordinates[name][0] == "from":
        letter = (get(coordinates[name][1])).split(",")  
        coord = (coordinates[name][2]).split(",")
        x = int(letter[0]) + int(coord[0])
        y = int(letter[1]) + int(coord[1])
        ans = str(x)+","+str(y)
        coordinates[name] = ["at",ans]
        return ans

def main():
    print(d1())

    

    
if __name__ == "__main__":
    main()