from collections import defaultdict

n = int(input())
a = input().split()
max_dict = defaultdict(lambda: -1)
b = []
for i in range(n):
    index = i + 1
    b.append(max_dict[a[i]])
    max_dict[a[i]] = index

ans = " ".join(map(str, b))
print(ans)
