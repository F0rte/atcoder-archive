list = input().split()
check = ["1", "2", "3", "4"]
ans = 0

for color in check:
    if list.count(color) == 2 or list.count(color) == 3:
        ans += 1
    elif list.count(color) == 4:
        ans += 2
    else:
        continue

print(ans)
