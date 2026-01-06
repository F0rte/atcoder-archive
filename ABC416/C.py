import math

n, k, x = map(int, input().split())
s_lst = []
total = n ** k
indexs = []

for _ in range(n):
    s_lst.append(input())

s_lst = sorted(s_lst)

while total >= n:
    total //= n
    indexs.append(math.ceil(x / total) - 1)
    x %= total
    if x == 0:
        x = total

ans = ""
for index in indexs:
    ans += s_lst[index]
print(ans)
