from collections import Counter

PATTERN = "roygbv"
letters = {
    'r': 1,
    'o': 2,
    'y': 3,
    'g': 4,
    'b': 5,
    'v': 6,
}



with open('d2.txt', 'r') as f:
    data = f.read()

def p1(data):
    last = 'r'
    ans = 0
    for c in data:
        if letters[c] <= letters[last]:
            ans += 6
        ans += letters[c] - letters[last]
        last = c

    return ans

def p2(data):
    colors = Counter(data)
    new_input = ""

    for c in "rvbgyo":
        new_input += c * colors[c]

    return(p1(new_input))

def main():
    print(p1(data))
    print(p2(data))

    #5561 too low

if __name__ == '__main__':
    main()
        