n = int(input())
garbage = []
for i in range(n):
    q, r = map(int, input().split())
    garbage.append([q, r])

q = int(input())
for i in range(q):
    t, d = map(int, input().split())
    q, r = garbage[t-1]
    s = d % q
    ans = d + r - s
    while ans < d:
        ans += q
    print(ans)
