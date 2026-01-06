n, r, l = map(int, input().split())
s = input()
ans = True

for i in range(r-1, l):
    if s[i] == "o":
        continue
    else:
        ans = False
        break

print("Yes") if ans else print("No")
