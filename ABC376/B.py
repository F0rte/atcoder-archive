def count(n, l, r, h, t):
    if h == "R":
        fix = l
        move = r
    else:
        fix = r
        move = l
    
    if move < fix < t:
        a = n + move - t
    elif t < fix < move:
        a = n - move + t
    else:
        a = abs(t - move)
    
    return a


n, q = map(int, input().split())
ans = 0
l = 1
r = 2

for _ in range(q):
    h, t = input().split()
    ans += count(n, int(l), int(r), h, int(t))
    if h == "L":
        l = t
    else:
        r = t

print(ans)
