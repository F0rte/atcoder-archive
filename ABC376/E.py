t = int(input())
for i in range(t):
    n, k = map(int, input().split())
    a = max(list(map(int, input().split())))
    b = sorted(list(map(int, input().split())))[:k]
    print(a * sum(b))