import sys

def sum_num(num: str) -> str:
    sum = 0
    for i in num:
        sum += int(i) ** 2
    return str(sum)

n = str(input())
lst = []
ans = False

if n == "1":
    print("Yes")
    sys.exit()

while n != "1":
    s_num = sum_num(n)
    n = s_num
    if n in lst:
        print("No")
        sys.exit()
    if n == "1":
        print("Yes")
        sys.exit()
    lst.append(s_num)
