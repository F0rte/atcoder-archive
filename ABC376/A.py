n, c = map(int, input().split())
t_list = input().split()
ans = 1
time = int(t_list[0])


for i in range(1, n):
    t = int(t_list[i])
    if t - time >= c:
        ans += 1
        time = t
    else:
        continue

print(ans)