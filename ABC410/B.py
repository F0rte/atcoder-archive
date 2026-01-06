n, q = map(int, input().split())
x_lst = input().split()

box_lst = [0 for _ in range(n)]
ans_lst = []

for x in x_lst:
    x = int(x)
    if x >= 1:
        ans_lst.append(str(x))
        box_lst[x-1] += 1
    else:
        i = box_lst.index(min(box_lst))
        box_lst[i] += 1
        ans_lst.append(str(i+1))

ans = " ".join(ans_lst)
print(ans)
