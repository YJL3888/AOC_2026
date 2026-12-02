from collections import defaultdict

count = defaultdict(int)

with open('d1.txt') as f:
    data = f.read().splitlines()
    for line in data:
        count[line] += 1

sorted_count = sorted(count.items(), key=lambda x: x[1], reverse=False)
ans = 1

for i in range(3):
    ans *= int(sorted_count[i][0])

print(ans)

    
    