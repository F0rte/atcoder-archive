n = int(input())
d_lst = list(map(int, input().split()))

for i in range(n-1):
    ans = [str(sum(d_lst[i:i+1+j])) for j in range(n-1-i)]
    print(" ".join(ans))
