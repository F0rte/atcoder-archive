s = input()
sharp_flag = True
ans = ""

for i in s:
    if i == "#":
        ans += "#"
        sharp_flag = True
    elif sharp_flag:
        ans += "o"
        sharp_flag = False
    else:
        ans += "."

print(ans)
