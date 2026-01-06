n, k = map(int, input().split())
s = str(input())
ans = 0


for i in range(n-k+1):
    state = s[i:i+k]
    if state == "O" * k:
        ans += 1
        s = s[:i] + "X"*k + s[i+k:]
    else:
        continue

print(ans)
