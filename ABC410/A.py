n = int(input())
ages = input().split()
k = int(input())

ans = 0

for i in ages:
    age = int(i)
    if k <= age:
        ans += 1

print(ans)
