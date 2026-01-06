n, m = map(int, input().split())
board = [0] * n
x = input().split()
a = input().split()

ans = 0

for i in range(m):
    board[int(x[i]) - 1] = int(a[i])

for i in range(n):
    if board[i] == 0:
        print(-1)
        exit()
    elif board[i] == 1:
        continue
    elif i == n - 1:
        s = board[i]
        ans += s - 1
        board[i+1] += s - 1
    else:
        ans = -1

print(ans)
